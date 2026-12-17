"""Buduje docs/podrecznik.html z docs/podrecznik.md (źródłem prawdy jest .md)."""

import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "podrecznik.md"
TARGET = ROOT / "docs" / "podrecznik.html"

CSS = """
body { font: 17px/1.6 -apple-system, sans-serif; color: #2d2a32; background: #fdfcfa;
       max-width: 780px; margin: 0 auto; padding: 24px; }
h2 { margin-top: 56px; border-bottom: 3px solid #e6dcf5; padding-bottom: 6px; }
code { background: #f1eef5; border-radius: 4px; padding: 1px 5px; font-size: 0.9em; }
pre { background: #f1eef5; border-radius: 8px; padding: 14px; overflow-x: auto; }
pre code { padding: 0; }
.box { border-left: 6px solid; border-radius: 8px; padding: 2px 16px; margin: 16px 0; }
.note { background: #e3effc; border-color: #8db9ea; }
.tip { background: #e4f5e6; border-color: #8fcf9a; }
.warning { background: #fdf3d3; border-color: #e9cb6a; }
.caution { background: #fce4e4; border-color: #e99a9a; }
.important { background: #efe6fa; border-color: #b99ce0; }
details { border: 1px solid #ddd6e8; border-radius: 8px; padding: 8px 14px; margin: 8px 0; }
summary { cursor: pointer; font-weight: 600; }
"""


def convert_boxes(text: str) -> str:
    """Zamienia ramki '> [!NOTE]' na <div>, które da się pokolorować."""
    result: list[str] = []
    inside = False
    for line in text.splitlines():
        start = re.match(r"> \[!(\w+)\]\s*$", line)
        if inside and (start or not line.startswith(">")):
            result += ["</div>", ""]
            inside = False
        if start:
            result.append(f'<div class="box {start[1].lower()}" markdown="1">')
            inside = True
        elif inside:
            result.append(line[1:].removeprefix(" "))
        else:
            result.append(line)
    if inside:
        result.append("</div>")
    return "\n".join(result)


def slugify(title: str, separator: str) -> str:
    """Kotwice jak na GitHubie, żeby spis treści działał w obu miejscach."""
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", separator)


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    text = text.replace("<details>", '<details markdown="1">')
    body = markdown.markdown(
        convert_boxes(text),
        extensions=["fenced_code", "md_in_html", "tables", "toc"],
        extension_configs={"toc": {"slugify": slugify}},
    )
    page = (
        '<!DOCTYPE html>\n<html lang="pl">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>Podręcznik AI Lab</title>\n<style>{CSS}</style>\n</head>\n"
        f"<body>\n{body}\n</body>\n</html>\n"
    )
    TARGET.write_text(page, encoding="utf-8")
    print(f"Zbudowano: {TARGET}")


if __name__ == "__main__":
    main()
