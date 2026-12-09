from pathlib import Path
import sqlite3
import unittest

ROOT = Path(__file__).parent
SQL = (ROOT / 'schema.sql').read_text()

class SchemaTest(unittest.TestCase):
    def setUp(self):
        self.db = d = sqlite3.connect(':memory:')
        d.executescript(SQL)
        d.executescript("""
          INSERT INTO evidence VALUES (1,'https://example.invalid/fixture','review','synthetic-1','row 1','2026-12-09','inferred');
          INSERT INTO job_families VALUES ('software-engineering','Software Engineering');
          INSERT INTO jobs VALUES ('software-developer','software-engineering','software-developer');
          INSERT INTO jobs VALUES ('software-test-engineer','software-engineering','software-test-engineer');
          INSERT INTO job_revisions VALUES ('software-developer',1,'Software Developer','Designs and maintains software','Implement, test, debug and maintain software','2026-12-09',1);
          INSERT INTO job_revisions VALUES ('software-test-engineer',1,'Software Test Engineer','Evaluates software quality','Design and run checks','2026-12-09',1);
          INSERT INTO job_title_aliases VALUES ('software-developer',1,'software engineer','Software Engineer','en-US','synonym',1);
          INSERT INTO job_title_aliases VALUES ('software-test-engineer',1,'software engineer','Software Engineer','en-US','ambiguous',1);
          INSERT INTO skills VALUES ('debugging','Debugging','Trace faults and verify fixes','skill','fixture','1','debugging',1);
          INSERT INTO skills VALUES ('python','Python','Read and write Python programs','tool','fixture','1','python',1);
          INSERT INTO job_skills VALUES ('software-developer',1,'debugging','core','working',1);
          INSERT INTO companies VALUES ('northwind','Northwind',NULL),('contoso','Contoso',NULL);
          INSERT INTO legal_employers VALUES ('northwind-inc','Northwind Inc','US','fixture','1',1),('contoso-inc','Contoso Inc','US','fixture','2',1);
          INSERT INTO boards VALUES ('board-a','fixture','northwind','northwind','https://example.invalid/northwind',1),('board-b','fixture','contoso','contoso','https://example.invalid/contoso',1);
          INSERT INTO job_postings VALUES ('p1','board-a','10','https://example.invalid/10');
          INSERT INTO job_posting_revisions VALUES ('p1',1,'Backend Software Engineer','northwind','northwind-inc',1,'hybrid','2026-12-09',NULL,'not_stated',NULL,1);
          INSERT INTO posting_job_matches VALUES ('p1',1,'software-developer',1,'duties','confirmed',1);
          INSERT INTO posting_requirement_groups VALUES ('p1',1,1,'required','any_of',1);
          INSERT INTO posting_requirement_items VALUES ('p1',1,1,1,'tool','Python','python',NULL,1);
          INSERT INTO immigration_filings VALUES ('f1','northwind-inc','dol_lca','1','H-1B','2026-01-01','certified','Software Engineer',NULL,NULL,1),
            ('f2','contoso-inc','dol_lca','2','H-1B','2026-01-01','certified','Software Engineer',NULL,NULL,1),
            ('f3','northwind-inc','dol_lca','3','H-1B','2026-01-01','certified','Engineer',NULL,NULL,1);
          INSERT INTO filing_job_matches VALUES ('f1','software-developer',1,'role','confirmed','Synthetic duties match',1),
            ('f2','software-developer',1,'role','confirmed','Synthetic duties match',1),
            ('f3','software-developer',1,'family','confirmed','Family only',1);
        """)

    def tearDown(self): self.db.close()
    def one(self, sql): return self.db.execute(sql).fetchone()[0]

    def test_scale_separate_grain(self):
        d=self.db
        d.executemany("INSERT INTO job_postings VALUES (?,'board-a',?,'https://example.invalid/ad')", ((f'i{i}',f'x{i}') for i in range(10000)))
        d.execute("INSERT INTO job_posting_revisions SELECT posting_id,1,'Software Engineer','northwind',NULL,NULL,NULL,'2026-12-09',NULL,'uninspected',NULL,1 FROM job_postings WHERE posting_id LIKE 'i%'")
        d.execute("INSERT INTO posting_job_matches SELECT posting_id,revision,'software-developer',1,'alias','confirmed',1 FROM job_posting_revisions WHERE posting_id LIKE 'i%'")
        self.assertEqual(self.one("SELECT count(*) FROM posting_job_matches WHERE job_id='software-developer'"),10001)
        self.assertEqual(self.one("SELECT count(*) FROM jobs WHERE job_id='software-developer'"),1)

    def test_alias_can_be_ambiguous(self):
        self.assertEqual(self.one("SELECT count(*) FROM job_title_aliases WHERE alias_key='software engineer'"),2)

    def test_alias_and_posting_title_are_separate(self):
        self.assertEqual(self.one("SELECT advertised_title FROM current_posting_revisions"),'Backend Software Engineer')
        self.assertEqual(self.one("SELECT canonical_title FROM current_job_revisions WHERE job_id='software-developer'"),'Software Developer')

    def test_archetypal_skill_not_exact_requirement(self):
        self.assertEqual(self.one("SELECT skill_id FROM job_skills WHERE job_id='software-developer'"),'debugging')
        self.assertEqual(self.one("SELECT skill_id FROM posting_requirement_items WHERE posting_id='p1'"),'python')

    def test_only_one_confirmed_role(self):
        self.db.execute("INSERT INTO posting_job_matches VALUES ('p1',1,'software-test-engineer',1,'alias','candidate',1)")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE posting_job_matches SET review_status='confirmed' WHERE job_id='software-test-engineer'")

    def test_two_employment_arrangements_are_allowed(self):
        self.db.executemany("INSERT INTO posting_employment_types VALUES ('p1',1,?,?,1)", [('part_time','contract'),('full_time','employee')])
        self.assertEqual(self.one("SELECT count(*) FROM posting_employment_types"),2)

    def test_filing_checks_entity_and_role_and_is_not_current_promise(self):
        self.assertEqual(self.db.execute("SELECT filing_id FROM reviewed_posting_filing_evidence").fetchall(),[('f1',)])
        self.assertEqual(self.one("SELECT sponsorship_statement FROM current_posting_revisions"),'not_stated')

    def test_listing_checks_cannot_cross_boards(self):
        self.db.execute("INSERT INTO board_checks VALUES (1,'board-b','2026-12-09','unavailable',NULL,1)")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO posting_observations VALUES ('p1','board-a',1,'listed',1)")
        self.db.execute("INSERT INTO board_checks VALUES (2,'board-a','2026-12-09','complete',0,1)")
        self.db.execute("INSERT INTO posting_observations VALUES ('p1','board-a',2,'not_listed',1)")
        self.assertEqual(self.one("SELECT state FROM posting_observations"),'not_listed')

    def test_requirement_revision_retained(self):
        self.db.execute("INSERT INTO job_posting_revisions VALUES ('p1',2,'Backend Engineer','northwind','northwind-inc',1,'hybrid','2026-12-10',NULL,'uninspected',NULL,1)")
        self.assertEqual(self.one("SELECT revision FROM current_posting_revisions"),2)
        self.assertEqual(self.one("SELECT revision FROM posting_requirement_items"),1)
        self.assertEqual(self.one("SELECT count(*) FROM reviewed_posting_filing_evidence"),0)

    def test_unmeasured_not_zero(self):
        self.db.execute("INSERT INTO ai_metrics VALUES ('m1','fixture-v1','task_share','Synthetic job measure','share',1)")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO job_ai_exposure VALUES ('software-developer',1,'m1','2026-12-09',0,NULL,'occupation_proxy','not_measured',1)")
        self.db.execute("INSERT INTO job_ai_exposure VALUES ('software-developer',1,'m1','2026-12-09',NULL,NULL,'occupation_proxy','not_measured',1)")
        self.assertIsNone(self.one("SELECT score FROM job_ai_exposure"))

    def test_uscis_employer_counts_are_not_role_evidence(self):
        self.db.execute("""INSERT INTO uscis_employer_year_counts
          (release_id,row_locator,fiscal_year,employer_name_as_reported,initial_approvals,continuing_denials,
           reviewed_employer_id,employer_match_evidence_id,evidence_id)
          VALUES ('synthetic','row:2',2026,'Northwind Inc',12,0,'northwind-inc',1,1)""")
        self.assertEqual(self.one("SELECT initial_approvals FROM uscis_employer_year_counts"),12)
        self.assertEqual(self.one("SELECT count(*) FROM reviewed_posting_h1b_lca_evidence"),1)
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO immigration_filings VALUES ('aggregate','northwind-inc','uscis_petition','fake','H-1B',NULL,'approved',NULL,NULL,NULL,1)")

    def test_e3_excluded_from_h1b_even_for_same_role_and_employer(self):
        self.db.execute("INSERT INTO immigration_filings VALUES ('e3','northwind-inc','dol_lca','4','E-3','2026-01-01','certified','Software Engineer',NULL,NULL,1)")
        self.db.execute("INSERT INTO filing_job_matches VALUES ('e3','software-developer',1,'role','confirmed','Synthetic duties match',1)")
        self.assertEqual(self.one("SELECT count(*) FROM reviewed_posting_filing_evidence"),2)
        self.assertEqual(self.db.execute("SELECT filing_id FROM reviewed_posting_h1b_lca_evidence").fetchall(),[('f1',)])

    def test_ai_tables_are_distinct_and_empty_without_inputs(self):
        for table in ('work_unit_exposure','occupation_ai_estimates','firm_ai_estimates',
                      'company_ai_observations','posting_ai_signals','role_occupation_exposure'):
            self.assertEqual(self.one('SELECT count(*) FROM '+table),0)


    def test_source_grain_fk_and_nullable_unmatched_task(self):
        self.db.executescript("""
          INSERT INTO ai_dataset_releases VALUES ('d','test','1',NULL,'https://example.invalid',NULL,'unreviewed',1);
          INSERT INTO ai_metrics VALUES ('m','v1','usage','Synthetic task usage','share',1);
          INSERT INTO ai_release_metrics VALUES ('d','m','task','usage');
          INSERT INTO work_unit_exposure VALUES ('d','row-1','m','task',NULL,'unmatched',NULL,'unknown',1);
        """)
        self.assertIsNone(self.one("SELECT score FROM work_unit_exposure"))
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO work_unit_exposure VALUES ('d','row-2','m','work_activity',NULL,'unmatched',NULL,'unknown',1)")

    def test_occupational_projection_uses_the_taxonomy_version(self):
        self.db.executescript("""
          INSERT INTO ai_dataset_releases VALUES ('d','test','1',NULL,'https://example.invalid',NULL,'unreviewed',1);
          INSERT INTO ai_metrics VALUES ('m','v1','usage','Synthetic exposure','share',1);
          INSERT INTO ai_release_metrics VALUES ('d','m','occupation','observed_exposure');
          INSERT INTO occupation_codes VALUES ('ONET','31','15-1252','Software Developer',1),('ONET','30','15-1252','Software Developer',1);
          INSERT INTO job_occupations VALUES ('software-developer',1,'ONET','31','15-1252','exact',1);
          INSERT INTO occupation_ai_estimates VALUES ('d','m','occupation','ONET','31','15-1252','equal','total',0.35,0.1,'estimated',1),
            ('d','m','occupation','ONET','30','15-1252','equal','total',0.99,0,'estimated',1);
        """)
        self.assertEqual(self.db.execute("SELECT estimate,unknown_weight_share FROM role_occupation_exposure").fetchall(),[(0.35,0.1)])

if __name__ == '__main__':
    unittest.main(verbosity=2)
