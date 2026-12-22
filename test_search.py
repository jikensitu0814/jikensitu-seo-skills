import unittest

from search import ROOT, search


class KnowledgeTests(unittest.TestCase):
    def test_domains(self):
        for domain, terms, page in [
            ("marketing", "RFM 會員", 6123),
            ("seo", "robots.txt noindex", 1675),
            ("programming", "padding 左右", 6055),
            ("analytics", "purchase transaction_id", 4288),
            ("web", "MX 優先", 5558),
            ("ai", "Perplexity 引用", 6349),
        ]:
            with self.subTest(domain=domain):
                hits = search(terms.split(), "zh", domain)
                self.assertIn(f"/zh/{page}.md", "\n".join(hits[:3]))
                self.assertTrue((ROOT / hits[0].splitlines()[1]).is_file())

    def test_language_and_no_match(self):
        self.assertIn("/ja/", search(["内部リンク"], "ja", "seo")[0])
        self.assertEqual(search(["missing_term_987654321"]), [])
