import unittest

from search import ROOT, search


class KnowledgeTests(unittest.TestCase):
    def test_domains(self):
        for domain, terms, page in [
            ("marketing", "RFM 會員", "RFM-會員分群與行銷應用"),
            ("seo", "robots.txt noindex", "robots.txt-與索引控制"),
            ("programming", "padding 左右", "CSS-Padding-內距設定"),
            ("analytics", "purchase transaction_id", "GA4-電商事件與營收追蹤"),
            ("web", "MX 優先", "DNS-MX-信箱收信設定"),
            ("ai", "Perplexity 引用", "Perplexity-SEO-引用來源查核"),
        ]:
            with self.subTest(domain=domain):
                hits = search(terms.split(), "zh", domain)
                self.assertIn(f"/zh/{page}.md", "\n".join(hits[:3]))
                self.assertTrue((ROOT / hits[0].splitlines()[1]).is_file())

    def test_topic_paths(self):
        articles = set(ROOT.glob("skills/*/articles/*/*.md"))
        self.assertTrue(articles)
        self.assertFalse(any(f.stem.isdigit() for f in articles))
        for f in articles:
            self.assertTrue(f.read_text(encoding="utf8").startswith("# "))

    def test_language_and_no_match(self):
        self.assertIn("/ja/", search(["内部リンク"], "ja", "seo")[0])
        self.assertEqual(search(["missing_term_987654321"]), [])
