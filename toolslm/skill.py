r'''Read web pages as Markdown past Cloudflare (`read_url`), find site `llms.txt` or Markdown docs (`find_docs`), convert HTML to Markdown (`html2md`), fetch and navigate uncloned GitHub repos (`fetch_repo`), and pack XML prompts (`repo2ctx`, `toolslm.xml`).

### Web reading (`toolslm.download`)

- doc sites: try `find_docs(url)` first, then `open_doc(doc_url)` (`exhash.skill`) for outline, `Base URL`, and numbered links; fall back to `read_url(url)` when none exists
- `read_url(url)`: static and Cloudflare-protected pages to Markdown (absolute links and images, fenced code, TeX MathML as `\(...\)` and `$$...$$`, non-HTML returned unchanged); `#fragment` or `selector=` scopes to one section; raises on HTTP errors or missing `#fragment`
- long web pages: compose `open_doc(read_url(url))` for outline, search, and section views    /avoids escaped string repr and output truncation
- JS-rendered SPAs or Cloudflare Turnstile challenges: use `fastcdp.skill`
- `html2md(s)`: HTML already in memory (e.g. `fastcdp` DOM or email bodies); defaults `ignore_links=True, ignore_images=True`, opposite of `read_url`
- raw `requests.Response` past Cloudflare (status, headers, bytes): `scrape_url` in `doc(toolslm.download)`; strip comments and `<details>` from Markdown: `clean_md`

### Remote repos and XML context (`toolslm.xml`)

- `fetch_repo(owner, ...)` (`await`): caches a GitHub repo by commit SHA and returns its local `Path`; explore with `open_doc(r)` (`exhash.skill`: directory index, `links()`, `open(n)` into file outlines) and `rg(..., r)` or `nbrg(..., r)` (`rgapi.skill`)
- `repo2ctx(owner, ...)` (`await`): XML prompt for another model (reuses `fetch_repo` cache) or `sigs_only=True` (`codesigs`, 12+ languages) overview; narrow with `folder=`, `exts=`, or `file_glob=` (use `fetch_repo` for interactive exploration)    /default cap is 10,000,000 characters
- downstream LLM prompts: `doc(toolslm.xml)` (`docs_xml`, `files2ctx`, `folder2ctx`, `nb2xml`, `sym2pkgctx`, `json_to_xml`); `sigs_only=True` also summarizes local folders or installed packages
- local files and notebooks: prefer `exhash.skill`, `rgapi.skill`, or `aidialog.dlgskill` over `folder2ctx`, `files2ctx`, `nb2xml`, or `sym2file` when reading
'''

from .download import read_url, find_docs, html2md
from .xml import fetch_repo, repo2ctx

__all__ = ['read_url', 'find_docs', 'html2md', 'fetch_repo', 'repo2ctx']
