"""Add reading controls and normalize the notes' existing TeX notation."""

import base64
import hashlib
import json
import os
import re
from pathlib import Path, PurePosixPath

from mkdocs.plugins import event_priority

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

# Large saved images, especially animated GIFs, can make a notebook tens of megabytes.
SAVED_IMAGE = re.compile(
    r"(?P<prefix><img\b[^>]*?\ssrc=)(?P<quote>[\"'])"
    r"data:image/(?P<extension>gif|png|jpeg|webp);base64,"
    r"(?P<data>[A-Za-z0-9+/=\r\n]{65536,})(?P=quote)",
    re.IGNORECASE,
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
    if page.file.src_uri.endswith(".ipynb"):
        media = Path(config.site_dir) / "assets" / "notebook-media"

        def move_image(match):
            content = base64.b64decode(match["data"])
            name = hashlib.sha256(content).hexdigest()
            target = media / f'{name}.{match["extension"].lower()}'
            if not target.exists():
                media.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
            relative = Path(os.path.relpath(target, Path(page.file.abs_dest_path).parent))
            quote = match["quote"]
            return f'{match["prefix"]}{quote}{relative.as_posix()}{quote} loading="lazy" decoding="async"'

        return SAVED_IMAGE.sub(move_image, output)

    # The stock theme fixes the root language at site level.
    if page.meta.get("reading_language") == "fa":
        return output.replace('<html lang="en"', '<html lang="fa" dir="rtl"', 1)
    return None


@event_priority(-100)
def on_post_build(*, config):
    """Keep Persian tokens and keep saved notebook output out of search snippets."""
    search_dir = Path(config.site_dir) / "search"
    index_path = search_dir / "search_index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    notebook_pages = tuple(f"{DRL}/notebooks/{kind}/" for kind in ("annotated", "original"))
    for entry in index["docs"]:
        if entry["location"].startswith(notebook_pages):
            entry["text"] = entry["text"][:256]
    index_path.write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    worker_path = search_dir / "worker.js"
    worker = worker_path.read_text(encoding="utf-8")
    fields = "      this.field('title');"
    if fields not in worker:
        raise RuntimeError("The MkDocs search worker changed; review its Unicode tokenizer.")
    unicode_pipeline = r"""
      const trimUnicode = token => token.update(word =>
        word.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, '')
      );
      lunr.Pipeline.registerFunction(trimUnicode, 'trimUnicode');
      this.pipeline.before(lunr.trimmer, trimUnicode);
      this.pipeline.remove(lunr.trimmer);
      this.searchPipeline.before(lunr.stemmer, trimUnicode);
"""
    worker_path.write_text(worker.replace(fields, unicode_pipeline + fields, 1), encoding="utf-8")
