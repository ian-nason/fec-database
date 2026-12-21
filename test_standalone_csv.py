"""Focused regression fixtures for the strict standalone-CSV loader (PR #4).

Tiny synthetic inputs only: these pin the loader's parsing semantics
(ragged records, trailing spill, embedded newlines/quotes, header rules,
row accounting, duplicate cycles, duplicate transactions, IE amendment
dedupe). They do not run the full build and do not revalidate the published
release's rows.
"""
import pathlib,tempfile,unittest
import duckdb
import build_database as build


class StandaloneCsvTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.base=pathlib.Path(self.temp.name)
        self.db=self.base/'fixture.duckdb'
        self.con=duckdb.connect(str(self.db),config={'memory_limit':'128MiB','threads':'1'})
    def tearDown(self):self.con.close();self.temp.cleanup()
    def load(self,text,cycle=2026,table='sample_csv',name='fixture.csv'):
        path=self.base/name
        path.write_text(text,encoding='utf-8')
        n=build.load_standalone_csv(self.con,table,path,cycle)
        self.assertFalse(path.with_name(path.name+'.canonical.csv').exists())
        return n

    def test_short_ragged_records_padded_to_header_width(self):
        n=self.load('A,B,C\n1,2,3\n4,5\n6\n')
        self.assertEqual(n,3)
        rows=self.con.execute('SELECT A,B,C FROM sample_csv ORDER BY A').fetchall()
        self.assertEqual(rows[0],('1','2','3'))
        self.assertEqual(rows[1][0],'4');self.assertEqual(rows[1][1],'5')
        self.assertFalse(rows[1][2])   # padded: empty/NULL, never dropped
        self.assertEqual(rows[2][0],'6');self.assertFalse(rows[2][1]);self.assertFalse(rows[2][2])

    def test_trailing_all_empty_spill_trimmed(self):
        n=self.load('A,B\n1,2,,\n')
        self.assertEqual(n,1)
        self.assertEqual(self.con.execute('SELECT A,B FROM sample_csv').fetchall(),[('1','2')])

    def test_nonempty_spill_stops_the_load(self):
        with self.assertRaisesRegex(ValueError,'Extra nonempty fields'):
            self.load('A,B\n1,2\n3,4,,x\n')
        tables={r[0] for r in self.con.execute(
            "SELECT table_name FROM information_schema.tables").fetchall()}
        self.assertNotIn('sample_csv',tables)  # nothing partial published
        self.assertFalse((self.base/'fixture.csv.canonical.csv').exists())

    def test_embedded_newlines_and_quotes_preserved(self):
        n=self.load('A,B\n"line1\nline2","he said ""hi"""\n')
        self.assertEqual(n,1)
        self.assertEqual(self.con.execute('SELECT A,B FROM sample_csv').fetchall(),
                         [('line1\nline2','he said "hi"')])

    def test_duplicate_header_rejected_case_insensitively(self):
        with self.assertRaisesRegex(ValueError,'Invalid, duplicate or reserved'):
            self.load('A,a\n1,2\n')

    def test_reserved_cycle_header_rejected(self):
        with self.assertRaisesRegex(ValueError,'Invalid, duplicate or reserved'):
            self.load('A,CYCLE\n1,2\n')

    def test_empty_header_name_rejected(self):
        with self.assertRaisesRegex(ValueError,'Invalid, duplicate or reserved'):
            self.load('A,\n1,2\n')

    def test_source_vs_loaded_row_accounting(self):
        # blank lines are skipped, every logical record is counted once, and
        # the return value equals the rows actually present for the cycle
        n=self.load('A,B\n1,2\n\n3,4\n\n5,6\n')
        self.assertEqual(n,3)
        self.assertEqual(self.con.execute(
            'SELECT COUNT(*) FROM sample_csv WHERE cycle=2026').fetchone()[0],3)

    def test_duplicate_cycle_refused_and_prior_rows_kept(self):
        self.load('A,B\n1,2\n')
        with self.assertRaisesRegex(ValueError,'already contains'):
            self.load('A,B\n9,9\n')
        self.assertEqual(self.con.execute('SELECT A,B FROM sample_csv').fetchall(),[('1','2')])

    def test_second_cycle_appends_and_new_columns_union(self):
        self.load('A,B\n1,2\n',cycle=2024)
        self.load('A,B,C\n3,4,5\n',cycle=2026)
        self.assertEqual(self.con.execute(
            'SELECT cycle,COUNT(*) FROM sample_csv GROUP BY cycle ORDER BY cycle').fetchall(),
            [(2024,1),(2026,1)])
        self.assertIsNone(self.con.execute(
            'SELECT C FROM sample_csv WHERE cycle=2024').fetchone()[0])

    def test_valid_duplicate_transactions_preserved(self):
        # identical rows are real repeated transactions, not errors: keep both
        n=self.load('A,B\nsame,10\nsame,10\n')
        self.assertEqual(n,2)
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM sample_csv WHERE A='same'").fetchone()[0],2)


class DedupeAmendmentTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.con=duckdb.connect(str(pathlib.Path(self.temp.name)/'fixture.duckdb'),
                                config={'memory_limit':'128MiB','threads':'1'})
        self.con.execute('CREATE TABLE independent_expenditures ('
                         'file_num VARCHAR, prev_file_num VARCHAR, cycle INTEGER, exp_amo VARCHAR)')
    def tearDown(self):self.con.close();self.temp.cleanup()
    def add(self,file_num,prev,cycle,amount):
        self.con.execute('INSERT INTO independent_expenditures VALUES (?,?,?,?)',
                         [file_num,prev,cycle,amount])

    def test_superseded_filings_removed_but_duplicates_and_amendments_kept(self):
        self.add('100','',2024,'10')     # original, superseded by 200
        self.add('200','100',2024,'12')  # A1, superseded by 400
        self.add('400','200',2024,'13')  # A2: the latest version, kept
        self.add('300','',2024,'5')      # a duplicate pair of valid identical
        self.add('300','',2024,'5')      #   transactions: BOTH preserved
        self.add('100','',2022,'7')      # same file_num, other cycle: kept
        removed=build.dedupe_ie_amendments(self.con)
        self.assertEqual(removed,2)      # exactly 100/2024 and 200/2024
        rows=self.con.execute('SELECT file_num,cycle FROM independent_expenditures '
                              'ORDER BY cycle,file_num').fetchall()
        self.assertEqual(rows,[('100',2022),('300',2024),('300',2024),('400',2024)])

    def test_rows_without_file_num_never_deleted(self):
        self.add('','',2024,'1')
        self.add(None,None,2024,'2')
        self.assertEqual(build.dedupe_ie_amendments(self.con),0)
        self.assertEqual(self.con.execute(
            'SELECT COUNT(*) FROM independent_expenditures').fetchone()[0],2)


if __name__=='__main__':unittest.main(verbosity=2)
