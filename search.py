"""Offline passage search for the Jikensitu article collection."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def search(terms, lang="zh", domain=None):
    terms = set(t.casefold() for t in terms if t.strip())
    if not terms:
        return []
    hits = []
    for path in sorted(ROOT.glob(f"skills/jikensitu-*/articles/{lang}/*.md")):
        if domain and path.parents[2].name != "jikensitu-" + domain:
            continue
        title, source, body = path.read_text(encoding="utf8").split("\n\n", 2)
        heading = ""
        best = 0
        for block in body.split("\n\n"):
            if block.startswith("##"):
                heading = block
                continue
            text = re.sub(r"\]\(https?://[^)]+\)", "]", block).strip()
            if not text:
                continue
            positions = [text.casefold().find(t) for t in terms]
            matches = [p for p in positions if p >= 0]
            if not matches:
                continue
            score = 5 * len(matches) + sum(3 * (t in title.casefold()) + 2 * (t in heading.casefold()) for t in terms)
            if score > best:
                best = score
                start = max(0, min(matches) - 55)
                excerpt = text[start:start + 320]
                result = f"{title}\n{path.relative_to(ROOT).as_posix()}\n{heading}\n{excerpt}\n{source.split(' · ')[0]}"
        if best:
            hits.append((best, result))
    return [text for _, text in sorted(hits, reverse=True)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="查詢己見室文章段落，請用空格分開關鍵詞")
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--lang", choices=["zh", "ja"], default="zh")
    parser.add_argument("--domain", choices=sorted(p.name[10:] for p in (ROOT / "skills").glob("jikensitu-*") if (p / "articles").is_dir()))
    args = parser.parse_args()
    results = search(args.terms, args.lang, args.domain)
    print("\n\n".join(results[:3]) or "找不到符合的正文，請縮短關鍵詞或改用其他語言。")
