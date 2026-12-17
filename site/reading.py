"""Add reading controls and normalize the notes' existing TeX notation."""

import re
from pathlib import PurePosixPath

DRL = PurePosixPath("deep-reinforcement-learning")
LANGUAGES = {
    "en": ("English", "ltr"),
    "fa": ("فارسی", "rtl"),
}

# Match code before TeX so backslashes in code examples stay literal.
MARKUP = re.compile(
    r"(?P<fence>^[ \t]*(?P<fence_token>`{3,}|~{3,})[^\n]*\n"
    r".*?^[ \t]*(?P=fence_token)[`~]*[ \t]*$)"
    r"|(?P<code>(?P<ticks>`+).*?(?P=ticks))"
    r"|(?P<tex>\\{1,2}\([^\n]*?\\{1,2}\)|\\{1,2}\[.*?\\{1,2}\])",
    re.MULTILINE | re.DOTALL,
)


def normalize_math(match):
    """Unescape TeX from sources that doubled both delimiters and commands."""
    tex = match["tex"]
    if tex is not None and tex.startswith(r"\\"):
        return tex.replace(r"\\", "\\")
    return match[0]


def on_page_markdown(markdown, *, page, config, files):
    path = PurePosixPath(page.file.src_uri)
    if path.parent.parent != DRL or path.parent.name not in LANGUAGES:
        return None

    language = path.parent.name
    alternate = "en" if language == "fa" else "fa"
    page.meta["reading_language"] = language
    page.meta["reading_direction"] = LANGUAGES[language][1]
    alternate_file = files.get_file_from_path(str(DRL / alternate / path.name))
    if alternate_file is not None:
        name, direction = LANGUAGES[alternate]
        page.meta["translation"] = {
            "url": alternate_file.url,
            "language": alternate,
            "name": name,
            "direction": direction,
        }

    if path.stem.isdecimal():
        chapter = int(path.stem)

        if chapter == 0 and language == "fa":
            digits = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
            chapters = {}
            for entry in files.documentation_pages():
                entry_path = PurePosixPath(entry.src_uri)
                if entry_path.parent == path.parent and entry_path.stem.isdecimal():
                    number = int(entry_path.stem)
                    if number > 0:
                        chapters[number] = entry.url
            page.meta["chapter_links"] = [
                (str(number).translate(digits), chapters[number])
                for number in sorted(chapters)
            ]
        for label, number in (("previous", chapter - 1), ("next", chapter + 1)):
            chapter_file = files.get_file_from_path(str(path.with_name(f"{number}.md")))
            if chapter_file is not None:
                page.meta[f"{label}_chapter"] = chapter_file.url
        outline = files.get_file_from_path(str(path.with_name("0.md")))
        if outline is not None:
            page.meta["chapter_outline"] = outline.url

    return MARKUP.sub(normalize_math, markdown)


def on_post_page(output, *, page, config):
    # The stock theme fixes the root language at site level.
    if page.meta.get("reading_language") == "fa":
        return output.replace('<html lang="en"', '<html lang="fa" dir="rtl"', 1)
    return None
