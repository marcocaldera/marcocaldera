import html
import re
from pathlib import Path

README_PATH = Path("README.md")


def replace_section(text, name, content):
    pattern = re.compile(
        rf"(<!-- {re.escape(name)}:start -->).*?(<!-- {re.escape(name)}:end -->)",
        re.DOTALL,
    )
    if not pattern.search(text):
        raise ValueError(f"README has no markers for section '{name}'")
    return pattern.sub(lambda match: f"{match[1]}\n{content}\n{match[2]}", text)


def as_blockquote(text):
    lines = html.escape(text, quote=False).splitlines()
    return "\n".join(f"> {line}" for line in lines)


def update_readme_section(name, content, path=README_PATH):
    text = path.read_text(encoding="utf-8")
    path.write_text(replace_section(text, name, content), encoding="utf-8")
