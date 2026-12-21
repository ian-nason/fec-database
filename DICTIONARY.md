# Data Dictionary

Source: [FEC Bulk Data](https://www.fec.gov/data/browse-data/?tab=bulk-data)

## candidate_committee_links

Which committees are authorized by which candidates

Rows: 74,889

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CAND_ID | VARCHAR | 0.0% | H0AK00055 | Candidate ID, joins across candidates and contribution tables |
| CAND_ELECTION_YR | INTEGER | 0.0% | 2000 |  |
| FEC_ELECTION_YR | VARCHAR | 0.0% | 2004 |  |
| CMTE_ID | VARCHAR | 0.0% | C00361626 | Committee ID, joins to committees table and contribution tables |
| CMTE_TP | VARCHAR | 0.0% | H |  |
| CMTE_DSGN | VARCHAR | 0.0% | P |  |
| LINKAGE_ID | VARCHAR | 0.0% | 56 |  |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## candidates

Candidate master: name, party, office, state, district, status

Rows: 77,809

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CAND_ID | VARCHAR | 0.0% | H0AK00055 | Candidate ID, joins across candidates and contribution tables |
| CAND_NAME | VARCHAR | 0.0% | GREENE, CLIFFORD MARK |  |
| CAND_PTY_AFFILIATION | VARCHAR | 0.1% | DEM |  |
| CAND_ELECTION_YR | INTEGER | 0.0% | 2000 |  |
| CAND_OFFICE_ST | VARCHAR | 0.0% | AK |  |
| CAND_OFFICE | VARCHAR | 0.0% | H |  |
| CAND_OFFICE_DISTRICT | VARCHAR | 0.8% | 00 |  |
| CAND_ICI | VARCHAR | 4.9% | C |  |
| CAND_STATUS | VARCHAR | 0.0% | N |  |
| CAND_PCC | VARCHAR | 17.9% | C00361626 | Candidate principal campaign committee, joins candidates to committees.CMTE_ID |
| CAND_ST1 | VARCHAR | 1.3% | PO BOX 20745 |  |
| CAND_ST2 | VARCHAR | 90.7% | PO BOX 374 |  |
| CAND_CITY | VARCHAR | 0.1% | JUNEAU |  |
| CAND_ST | VARCHAR | 1.0% | AK |  |
| CAND_ZIP | VARCHAR | 1.4% | 99802 |  |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## committee_contributions

PAC/party contributions to candidates

Rows: 5,360,417

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CMTE_ID | VARCHAR | 0.0% | C00379735 | Committee ID, joins to committees table and contribution tables |
| AMNDT_IND | VARCHAR | 0.0% | N | Amendment indicator (N=new, A=amendment, T=termination) |
| RPT_TP | VARCHAR | 0.0% | Q2 | Report type code |
| TRANSACTION_PGI | VARCHAR | 2.0% | G |  |
| IMAGE_NUM | VARCHAR | 0.0% | 25971574853 |  |
| TRANSACTION_TP | VARCHAR | 0.0% | 24K |  |
| ENTITY_TP | VARCHAR | 2.4% | CAN | Entity type (IND=individual, COM=committee, etc.) |
| NAME | VARCHAR | 1.3% | MARTINEZ, MEL |  |
| CITY | VARCHAR | 1.4% | ORLANDO |  |
| STATE | VARCHAR | 1.4% | CO |  |
| ZIP_CODE | VARCHAR | 1.4% | 32806 |  |
| EMPLOYER | VARCHAR | 100.0% | U.S. HOUSE OF REPRESENTATIVES |  |
| OCCUPATION | VARCHAR | 100.0% | ATTORNEY |  |
| TRANSACTION_DT | DATE | 0.5% | 2003-02-16 |  |
| TRANSACTION_AMT | DOUBLE | 0.0% | 1000.0 |  |
| OTHER_ID | VARCHAR | 0.0% | C00376152 |  |
| CAND_ID | VARCHAR | 0.3% | H2CO07063 | Candidate ID, joins across candidates and contribution tables |
| TRAN_ID | VARCHAR | 0.7% | 0326200333E668 | Transaction identifier within a committee |
| FILE_NUM | VARCHAR | 0.5% | 126081 |  |
| MEMO_CD | VARCHAR | 98.3% | X |  |
| MEMO_TEXT | VARCHAR | 89.4% | * IN-KIND: DOMAIN REGISTRATION |  |
| SUB_ID | VARCHAR | 0.0% | 4120820051062509975 | Unique submission/transaction ID |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## committee_to_committee

Transfers between committees

Rows: 48,748,990

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CMTE_ID | VARCHAR | 0.0% | C00386151 | Committee ID, joins to committees table and contribution tables |
| AMNDT_IND | VARCHAR | 0.0% | N | Amendment indicator (N=new, A=amendment, T=termination) |
| RPT_TP | VARCHAR | 0.0% | YE | Report type code |
| TRANSACTION_PGI | VARCHAR | 1.7% | P |  |
| IMAGE_NUM | VARCHAR | 0.0% | 23020201726 |  |
| TRANSACTION_TP | VARCHAR | 0.0% | 16C |  |
| ENTITY_TP | VARCHAR | 0.5% | PTY | Entity type (IND=individual, COM=committee, etc.) |
| NAME | VARCHAR | 0.2% | BEAUPREZ FOR CONGRESS  (CO/H07) |  |
| CITY | VARCHAR | 0.2% | WHEAT RIDGE |  |
| STATE | VARCHAR | 0.2% | CO |  |
| ZIP_CODE | VARCHAR | 0.2% | 80034 |  |
| EMPLOYER | VARCHAR | 19.5% | SELF |  |
| OCCUPATION | VARCHAR | 19.4% | CONSULTANT |  |
| TRANSACTION_DT | DATE | 0.1% | 2003-12-31 |  |
| TRANSACTION_AMT | DOUBLE | 0.0% | 15000.0 |  |
| OTHER_ID | VARCHAR | 80.8% | C00075820 |  |
| TRAN_ID | VARCHAR | 0.2% | 17694675 | Transaction identifier within a committee |
| FILE_NUM | VARCHAR | 0.2% | 150400 |  |
| MEMO_CD | VARCHAR | 19.0% | X |  |
| MEMO_TEXT | VARCHAR | 50.7% | DUES 2003 |  |
| SUB_ID | VARCHAR | 0.0% | 1050520030000101517 | Unique submission/transaction ID |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## committees

Committee master: name, type, party, treasurer, connected org

Rows: 186,036

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CMTE_ID | VARCHAR | 0.0% | C00000042 | Committee ID, joins to committees table and contribution tables |
| CMTE_NM | VARCHAR | 0.0% | HALLMARK CARDS PAC |  |
| TRES_NM | VARCHAR | 5.0% | Michael J. Lynch |  |
| CMTE_ST1 | VARCHAR | 0.1% | 3600 W. Lake Avenue |  |
| CMTE_ST2 | VARCHAR | 77.7% | PO BOX 419580 |  |
| CMTE_CITY | VARCHAR | 0.1% | Glenview |  |
| CMTE_ST | VARCHAR | 0.1% | MO |  |
| CMTE_ZIP | VARCHAR | 0.1% | 60025 |  |
| CMTE_DSGN | VARCHAR | 0.0% | U |  |
| CMTE_TP | VARCHAR | 0.0% | Q |  |
| CMTE_PTY_AFFILIATION | VARCHAR | 59.4% | UNK |  |
| CMTE_FILING_FREQ | VARCHAR | 0.0% | Q |  |
| ORG_TP | VARCHAR | 77.8% | C |  |
| CONNECTED_ORG_NM | VARCHAR | 51.6% | ILLINOIS TOOL WORKS INC |  |
| CAND_ID | VARCHAR | 63.1% | H6WA05023 | Candidate ID, joins across candidates and contribution tables |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## communication_costs

Internal communications supporting/opposing candidates

Rows: 25,803

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CMTE_ID | VARCHAR | 0.0% | C70000112 | Committee ID, joins to committees table and contribution tables |
| CMTE_NM | VARCHAR | 0.0% | AFL-CIO COPE POLITICAL CONTRIBUTIONS COMMITTEE |  |
| CAND_ID | VARCHAR | 0.0% | H0NY20095 | Candidate ID, joins across candidates and contribution tables |
| CAND_NAME | VARCHAR | 0.0% | GIBSON, CHRIS P |  |
| CAND_OFFICE | VARCHAR | 0.0% | H |  |
| CAND_STATE | VARCHAR | 0.0% | NY |  |
| CAND_OFFICE_DISTRICT | VARCHAR | 0.0% | 20 |  |
| CAND_PTY_AFFILIATION | VARCHAR | 0.0% | REP |  |
| TRANSACTION_DT | DATE | 0.1% | 2010-10-29 |  |
| TRANSACTION_AMT | DOUBLE | 0.0% | 17194.83 |  |
| TRANSACTION_TP | VARCHAR | 0.0% | 24N |  |
| COMMUNICATION_TP | VARCHAR | 1.6% | DM |  |
| COMMUNICATION_CLASS | VARCHAR | 2.2% | M |  |
| SUPPORT_OPPOSE_IND | VARCHAR | 1.2% | O |  |
| IMAGE_NUM | VARCHAR | 0.0% | http://docquery.fec.gov/cgi-bin/fecimg/?11030583334 |  |
| LINE_NUM | VARCHAR | 100.0% | 23 |  |
| FORM_TP_CD | VARCHAR | 0.0% | F7 |  |
| SCHED_TP_CD | VARCHAR | 0.0% | F76 |  |
| TRAN_ID | VARCHAR | 15.1% | F760407131410781 | Transaction identifier within a committee |
| SUB_ID | VARCHAR | 0.0% | 2061420111140795867 | Unique submission/transaction ID |
| FILE_NUM | VARCHAR | 1.2% | 721035 |  |
| RPT_YR | VARCHAR | 0.0% | 2010 |  |
| CAND_STATE_DESCRIPTION | VARCHAR | 0.0% | NEW YORK |  |
| CAND_PTY_AFFILIATION_DESCRIPTION | VARCHAR | 0.0% | Republican Party |  |
| PURPOSE | VARCHAR | 100.0% | 2014 GENERAL |  |
| cycle | INTEGER | 0.0% | 2010 | Election cycle (even year), present in all FEC tables |

## electioneering_communications

Broadcast ads mentioning candidates near elections

Rows: 1,723

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CANDIDATE_ID | VARCHAR | 16.1% | S8WI00026 |  |
| CANDIDATE_NAME | VARCHAR | 16.4% | FEINGOLD, RUSSELL D |  |
| CANDIDATE_OFFICE | VARCHAR | 16.4% | S |  |
| CANDIDATE_STATE | VARCHAR | 16.4% | WI |  |
| CANDIDATE_DISTRICT | VARCHAR | 16.4% | 00 |  |
| COMMITTEE_ID | VARCHAR | 0.0% | C30001648 |  |
| COMMITTEE_NAME | VARCHAR | 0.0% | AMERICAN ACTION NETWORK |  |
| SB_IMAGE_NUM | VARCHAR | 0.0% | 10932121746 |  |
| PAYEE_NAME | VARCHAR | 0.0% | SMART MEDIA GROUP |  |
| PAYEE_STREET | VARCHAR | 0.0% | 814 KING STREET STE 400 |  |
| PAYEE_CITY | VARCHAR | 0.0% | ALEXANDRIA |  |
| PAYEE_STATE | VARCHAR | 0.2% | VA |  |
| DISBURSEMENT_DESCRIPTION | VARCHAR | 8.4% | MEDIA TV AD PRODUCTION - BUCKET |  |
| DISBURSEMENT_DATE | DATE | 0.0% | 2010-09-30 |  |
| COMMUNICATION_DATE | DATE | 1.3% | 2010-09-30 |  |
| PUBLIC_DISBURSEMENT_DATE | DATE | 0.3% | 2010-09-30 |  |
| REPORTED_DISBURSEMENT_AMOUNT | DOUBLE | 0.0% | 290395.0 |  |
| NUMBER_OF_CANDIDATES | VARCHAR | 0.0% | 1 |  |
| CALCULATED_CANDIDATE_SHARE | DOUBLE | 0.0% | 290395.0 |  |
| cycle | INTEGER | 0.0% | 2010 | Election cycle (even year), present in all FEC tables |

## independent_expenditures

Independent expenditures for/against candidates

Rows: 635,599

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| cand_id | VARCHAR | 8.9% | P80003338 |  |
| cand_name | VARCHAR | 0.0% | OBAMA, BARACK |  |
| spe_id | VARCHAR | 0.0% | C90011156 |  |
| spe_nam | VARCHAR | 0.0% | Working America |  |
| ele_type | VARCHAR | 0.0% | G |  |
| can_office_state | VARCHAR | 21.2% | CO |  |
| can_office_dis | VARCHAR | 0.1% | 00 |  |
| can_office | VARCHAR | 0.1% | P |  |
| cand_pty_aff | VARCHAR | 10.1% | DEMOCRATIC PARTY |  |
| exp_amo | DOUBLE | 0.0% | 13.3 |  |
| exp_date | DATE | 12.6% | 2012-10-16 |  |
| agg_amo | DOUBLE | 0.1% | 226897.23 |  |
| sup_opp | VARCHAR | 0.0% | O |  |
| pur | VARCHAR | 0.0% | Salary and Benefits |  |
| pay | VARCHAR | 0.1% | Walker, Damon |  |
| file_num | VARCHAR | 0.0% | 1092487 |  |
| amndt_ind | VARCHAR | 0.0% | N |  |
| tran_id | VARCHAR | 0.0% | VN7CZ57S65 |  |
| image_num | VARCHAR | 0.0% | 201608049022176936 |  |
| receipt_dat | DATE | 0.0% | 2012-10-18 |  |
| fec_election_yr | VARCHAR | 0.0% | 2012 |  |
| prev_file_num | VARCHAR | 88.3% | 808340 |  |
| dissem_dt | DATE | 55.2% | 2014-05-02 |  |
| cycle | INTEGER | 0.0% | 2012 | Election cycle (even year), present in all FEC tables |

## individual_contributions

Every individual donation: name, employer, occupation, amount, date

Rows: 289,179,473

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CMTE_ID | VARCHAR | 0.0% | C00369926 | Committee ID, joins to committees table and contribution tables |
| AMNDT_IND | VARCHAR | 0.0% | N | Amendment indicator (N=new, A=amendment, T=termination) |
| RPT_TP | VARCHAR | 0.0% | Q1 | Report type code |
| TRANSACTION_PGI | VARCHAR | 15.9% | P |  |
| IMAGE_NUM | VARCHAR | 0.0% | 25990196287 |  |
| TRANSACTION_TP | VARCHAR | 0.0% | 15C |  |
| ENTITY_TP | VARCHAR | 0.2% | CAN | Entity type (IND=individual, COM=committee, etc.) |
| NAME | VARCHAR | 0.0% | PRIOR, CORNELIUS B |  |
| CITY | VARCHAR | 0.0% | ROME |  |
| STATE | VARCHAR | 0.1% | GA |  |
| ZIP_CODE | VARCHAR | 0.1% | 30161 |  |
| EMPLOYER | VARCHAR | 4.4% | ATLANTIC TELE-NETWORK INC |  |
| OCCUPATION | VARCHAR | 4.1% | PRESIDENT |  |
| TRANSACTION_DT | DATE | 0.0% | 2003-03-14 |  |
| TRANSACTION_AMT | DOUBLE | 0.0% | 2000.0 |  |
| OTHER_ID | VARCHAR | 41.9% | H2GA11131 |  |
| TRAN_ID | VARCHAR | 0.2% | SA11D.7240 | Transaction identifier within a committee |
| FILE_NUM | VARCHAR | 0.2% | 166845 |  |
| MEMO_CD | VARCHAR | 99.4% | X |  |
| MEMO_TEXT | VARCHAR | 41.9% | PARTNERSHIP->DORSEY NATIONAL FUND |  |
| SUB_ID | VARCHAR | 0.0% | 4042320031031003165 | Unique submission/transaction ID |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## operating_expenditures

Committee operating expenditures: payee, purpose, amount

Rows: 20,066,697

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CMTE_ID | VARCHAR | 0.0% | C00010603 | Committee ID, joins to committees table and contribution tables |
| AMNDT_IND | VARCHAR | 0.0% | A | Amendment indicator (N=new, A=amendment, T=termination) |
| RPT_YR | VARCHAR | 0.0% | 2003 |  |
| RPT_TP | VARCHAR | 0.0% | M11 | Report type code |
| IMAGE_NUM | VARCHAR | 0.0% | 24961556804 |  |
| LINE_NUM | VARCHAR | 0.0% | 21B |  |
| FORM_TP_CD | VARCHAR | 0.0% | F3X |  |
| SCHED_TP_CD | VARCHAR | 0.0% | SB |  |
| NAME | VARCHAR | 0.1% | CAPITOL GAINS CORP. |  |
| CITY | VARCHAR | 0.3% | CHICAGO |  |
| STATE | VARCHAR | 0.3% | FL |  |
| ZIP_CODE | VARCHAR | 0.5% | 33173 |  |
| TRANSACTION_DT | DATE | 0.0% | 2003-10-07 |  |
| TRANSACTION_AMT | DOUBLE | 0.0% | 4000.0 |  |
| TRANSACTION_PGI | VARCHAR | 48.1% | O |  |
| PURPOSE | VARCHAR | 0.5% | FUNDRAISING FEES |  |
| CATEGORY | VARCHAR | 72.8% | IA |  |
| CATEGORY_DESC | VARCHAR | 73.8% | Administrative/Salary/Overhead Expenses  |  |
| MEMO_CD | VARCHAR | 73.0% | X |  |
| MEMO_TEXT | VARCHAR | 78.9% | BANK FEES |  |
| ENTITY_TP | VARCHAR | 7.4% | ORG | Entity type (IND=individual, COM=committee, etc.) |
| SUB_ID | VARCHAR | 0.0% | 4121320041046623499 | Unique submission/transaction ID |
| FILE_NUM | VARCHAR | 0.0% | 152566 |  |
| TRAN_ID | VARCHAR | 0.0% | DISB00021831WJ | Transaction identifier within a committee |
| BACK_REF_TRAN_ID | VARCHAR | 79.1% | B21(B)330 |  |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## v_candidate_totals

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |
| CMTE_ID | VARCHAR | 0.0% | C00386078 | Committee ID, joins to committees table and contribution tables |
| cand_ids | VARCHAR | 0.0% | S6KS00080 |  |
| candidate_names | VARCHAR | 0.0% | COLE, TOM JEFFERY |  |
| party | VARCHAR | 0.0% | REP |  |
| office | VARCHAR | 0.0% | H |  |
| state | VARCHAR | 0.0% | TX |  |
| num_contributions | BIGINT | 0.0% | 1 |  |
| net_individual | DOUBLE | 0.0% | 621.0 |  |

## v_daily_donations

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| date | DATE | 0.0% | 2003-03-22 |  |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |
| num_donations | BIGINT | 0.0% | 328 |  |
| total_amount | DOUBLE | 0.0% | 599225.0 |  |
| avg_amount | DOUBLE | 0.0% | 695.3646616541354 |  |
| median_amount | DOUBLE | 0.0% | 500.0 |  |

## v_pac_to_candidate

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| pac_name | VARCHAR | 0.0% | ERNST & YOUNG POLITICAL ACTION COMMITTEE |  |
| connected_org | VARCHAR | 41.8% | ERNST & YOUNG LLP |  |
| candidate_name | VARCHAR | 0.0% | COLLINS, SUSAN M. |  |
| candidate_party | VARCHAR | 0.0% | REP |  |
| office | VARCHAR | 0.0% | H |  |
| state | VARCHAR | 0.0% | ME |  |
| transaction_type | VARCHAR | 0.0% | 24K |  |
| amount | DOUBLE | 0.0% | 1000.0 |  |
| date | DATE | 0.0% | 2003-02-16 |  |
| cycle | INTEGER | 0.0% | 2004 | Election cycle (even year), present in all FEC tables |

## v_top_donors

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| NAME | VARCHAR |  |  |  |
| EMPLOYER | VARCHAR |  |  |  |
| OCCUPATION | VARCHAR |  |  |  |
| STATE | VARCHAR |  |  |  |
| num_contributions | BIGINT |  |  |  |
| net_donated | DOUBLE |  |  |  |
| first_cycle | INTEGER |  |  |  |
| last_cycle | INTEGER |  |  |  |
| num_committees | BIGINT |  |  |  |
