"""PDF text behind the `PdfText` seam (plan.md §3; tools-evaluation.md §3, §8 D2).

`pypdf` is the pipeline's one dependency (pinned in `pipeline/requirements.txt`). It is named in this module only,
and it is never imported into the pipeline's own process: a PDF from the web is parsed in a child interpreter that
gets the bytes on standard input, returns the page texts as JSON, and is killed when it passes its time limit. A
damaged or hostile file can then cost at most that time and that child's memory.

When `pypdf` is not installed the reader says so (`pdf_reader_missing`) and the page is dropped with that reason;
the rest of the pipeline runs as before.
"""
import json
import os
import subprocess
import sys
from typing import Protocol

PDF_SECONDS = 60
MAX_PDF_PAGES = 1500
MAX_PDF_TEXT_CHARS = 5_000_000

# Runs in the child (`python -P -E -c`): the current directory is not on its import path and PYTHON* variables
# are ignored, so a file named pypdf.py next to where the pipeline runs is never imported.
_CHILD = r"""
import io, json, sys
max_pages, max_chars = int(sys.argv[1]), int(sys.argv[2])
try:
    import resource                      # POSIX only: at most 2 GB of memory for this child
    resource.setrlimit(resource.RLIMIT_AS, (2 << 30, 2 << 30))
except Exception:
    pass
try:
    import pypdf
except ImportError:
    sys.exit(3)
try:
    reader = pypdf.PdfReader(io.BytesIO(sys.stdin.buffer.read()))
    if reader.is_encrypted:
        sys.exit(4)
    pages, size = [], 0
    for n, page in enumerate(reader.pages):
        if n >= max_pages or size >= max_chars:
            break
        text = (page.extract_text() or "")[:max_chars - size]
        size += len(text)
        pages.append(text)
except SystemExit:
    raise
except BaseException:
    sys.exit(4)
sys.stdout.write(json.dumps(pages))
"""


_ENV_KEPT = ("SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC", "PATHEXT", "PATH", "TEMP", "TMP", "TMPDIR", "USERPROFILE",
             "HOMEDRIVE", "HOMEPATH", "LOCALAPPDATA", "APPDATA", "PROGRAMDATA", "HOME", "LANG", "LC_ALL",
             "NUMBER_OF_PROCESSORS", "PROCESSOR_ARCHITECTURE", "XDG_RUNTIME_DIR", "XDG_CONFIG_HOME", "XDG_CACHE_HOME")


def child_env():
    """The environment a child process gets: where the system and the user's files are, and nothing else.

    A child that parses or renders web content never inherits the keys the pipeline reads from the environment.
    """
    return {name: value for name, value in os.environ.items() if name.upper() in _ENV_KEPT}


class PdfError(Exception):
    """A PDF that gave no text. `reason` is one of pdf_reader_missing, pdf_unreadable, pdf_timeout."""

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


class PdfText(Protocol):
    def pages(self, data: bytes) -> list:
        """The text of each page, in order. Raises PdfError with the reason when the file cannot be read."""


class PypdfText:
    """PdfText with pypdf, in a child process with a time limit."""

    def __init__(self, timeout=PDF_SECONDS, command=None):
        self.timeout = timeout
        self.command = command or [sys.executable, "-P", "-E", "-c", _CHILD]

    def pages(self, data):
        try:
            done = subprocess.run(self.command + [str(MAX_PDF_PAGES), str(MAX_PDF_TEXT_CHARS)], input=data,
                                  capture_output=True, timeout=self.timeout, check=False, env=child_env())
        except subprocess.TimeoutExpired:      # run() has already killed the child
            raise PdfError("pdf_timeout") from None
        except OSError:
            raise PdfError("pdf_reader_missing") from None
        if done.returncode == 3:
            raise PdfError("pdf_reader_missing")
        if done.returncode != 0:
            raise PdfError("pdf_unreadable")
        try:
            pages = json.loads(done.stdout.decode("utf-8"))
        except ValueError:
            raise PdfError("pdf_unreadable") from None
        if not isinstance(pages, list) or not all(isinstance(p, str) for p in pages):
            raise PdfError("pdf_unreadable")
        return pages[:MAX_PDF_PAGES]
