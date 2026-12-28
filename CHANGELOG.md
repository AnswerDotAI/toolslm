# Release notes

<!-- do not remove -->

## 0.3.55

### New Features

- Select and convert sections of HTML in one parse ([#112](https://github.com/AnswerDotAI/toolslm/pull/112)), thanks to [@jph00](https://github.com/jph00)


## 0.3.54

### New Features

- Avoid fetching the same documentation twice when HEAD is unavailable ([#109](https://github.com/AnswerDotAI/toolslm/pull/109)), thanks to [@jph00](https://github.com/jph00)


## 0.3.53

### Bug Fixes

- Keep GitHub downloads inside the cache and resolve anchors nested in headings ([#108](https://github.com/AnswerDotAI/toolslm/pull/108)), thanks to [@jph00](https://github.com/jph00)


## 0.3.52

### Bug Fixes

- Keep repository selections inside the checkout and clarify context limits ([#107](https://github.com/AnswerDotAI/toolslm/pull/107)), thanks to [@jph00](https://github.com/jph00)


## 0.3.51

### Bug Fixes

- Resolve repository names and escaped fragments correctly ([#106](https://github.com/AnswerDotAI/toolslm/pull/106)), thanks to [@jph00](https://github.com/jph00)


## 0.3.50

### Breaking Changes

- Remove deprecated minipy, shell, inspecttools, and `get_llmstxt`; delegate XML and fences to fastcore ([#104](https://github.com/AnswerDotAI/toolslm/pull/104)), thanks to [@jph00](https://github.com/jph00)

### New Features

- Add `fetch_repo` and pyskills entry point, switch download helpers to cloudscraper, and drop httpx and legacy `read_md`/`read_html` ([#105](https://github.com/AnswerDotAI/toolslm/issues/105))


## 0.3.49

### New Features

- Add `read_url` and `scrape_url` for Cloudflare-aware fetching with section extraction and TeX math; html2md fences code and resolves URLs ([#103](https://github.com/AnswerDotAI/toolslm/issues/103))

### Bugs Squashed

- Update CLI flags for fastcore.script hyphenation ([#102](https://github.com/AnswerDotAI/toolslm/pull/102)), thanks to [@jph00](https://github.com/jph00)


## 0.3.48

### New Features

- Remove `md_hier` and `read_md` modules, replaced by exhash ([#101](https://github.com/AnswerDotAI/toolslm/issues/101))


## 0.3.47

### New Features

- Move funccall to fastcore; keep minipy in new toolslm.minipy module ([#100](https://github.com/AnswerDotAI/toolslm/issues/100))

### Bugs Squashed

- carry param descriptions as Annotated metadata; unwrap Annotated in `handle_type` ([#99](https://github.com/AnswerDotAI/toolslm/pull/99)), thanks to [@erikgaas](https://github.com/erikgaas)


## 0.3.46

### New Features

- Remove Sections.`__getitem__` override now that fastcore handles slicing ([#98](https://github.com/AnswerDotAI/toolslm/issues/98))


## 0.3.45

### New Features

- Show section sizes in listings and add a HeadingDict orientation repr ([#97](https://github.com/AnswerDotAI/toolslm/pull/97)), thanks to [@jph00](https://github.com/jph00)
- Add link numbering, section addressing, search(), and follow() to `md_hier` for URL-free document navigation ([#96](https://github.com/AnswerDotAI/toolslm/issues/96))


## 0.3.44

### New Features

- Replace inline lnhash logic with fastcore.tools.lnhash; rename lnhashes→lnhashs ([#95](https://github.com/AnswerDotAI/toolslm/issues/95))
- Add line-addressed views, file-based parsing, and refresh to HeadingDict for exhash-compatible section editing ([#94](https://github.com/AnswerDotAI/toolslm/issues/94))


## 0.3.43

### New Features

- Add pyskill, HeadingDict navigation methods (paths/at/find) ([#93](https://github.com/AnswerDotAI/toolslm/issues/93))


## 0.3.42

### New Features

- Make `handle_type` public, add `union_schema` to filter non-schemable union members, and raise on missing/unrepresentable type annotations ([#92](https://github.com/AnswerDotAI/toolslm/issues/92))


## 0.3.41

### New Features

- async ghapi v2 compat ([#91](https://github.com/AnswerDotAI/toolslm/issues/91))


## 0.3.40

- rename python to minipy


## 0.3.39

### New Features

- Refactor `_find_frame_dict` to search caller frame and fall back to `__main__` globals ([#90](https://github.com/AnswerDotAI/toolslm/issues/90))


## 0.3.38

### New Features

- Default unspecialised list/set schemas to string items for LLM compatibility ([#87](https://github.com/AnswerDotAI/toolslm/issues/87))


## 0.3.37

### New Features

- Coerce LLM container input mistakes in `call_func` ([#86](https://github.com/AnswerDotAI/toolslm/issues/86))
- Support tuple schema generation for OpenAI/Gemini compatibility ([#85](https://github.com/AnswerDotAI/toolslm/pull/85)), thanks to [@jackhogan](https://github.com/jackhogan)


## 0.3.36

### New Features

- Support tuple schema generation for OpenAI/Gemini compatibility ([#85](https://github.com/AnswerDotAI/toolslm/pull/85)), thanks to [@jackhogan](https://github.com/jackhogan)
- Make symsrc easier to use in pyrun. ([#84](https://github.com/AnswerDotAI/toolslm/pull/84)), thanks to [@PiotrCzapla](https://github.com/PiotrCzapla)


## 0.3.35

### New Features

- Refactor type handling: replace `_types`/`_handle_container`/`_schema_for_type` with unified `_type_str`/`_handle_type`, expose `type_map`, and add set/Union/dict support ([#83](https://github.com/AnswerDotAI/toolslm/issues/83))
- Unify container and type schema dispatch ([#82](https://github.com/AnswerDotAI/toolslm/issues/82))


## 0.3.34

### New Features

- Add Python identifier sanitization helpers ([#81](https://github.com/AnswerDotAI/toolslm/pull/81)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.3.33

### Bugs Squashed

- fix: remove stale type key from union schemas ([#80](https://github.com/AnswerDotAI/toolslm/pull/80)), thanks to [@thechandru](https://github.com/thechandru)


## 0.3.32

### New Features

- Add proper JSON Schema tuple support with prefixItems, ellipsis, and simplified container handling ([#79](https://github.com/AnswerDotAI/toolslm/issues/79))


## 0.3.31

### New Features

- look for `__dialog_name` ([#78](https://github.com/AnswerDotAI/toolslm/issues/78))


## 0.3.30

### New Features

- Skip builtin types (e.g. object) from nested schema generation ([#77](https://github.com/AnswerDotAI/toolslm/issues/77))
- run sync tools with threads in `call_func_async` ([#73](https://github.com/AnswerDotAI/toolslm/pull/73)), thanks to [@KeremTurgutlu](https://github.com/KeremTurgutlu)


## 0.3.29

### New Features

- run sync tools with threads in `call_func_async` ([#73](https://github.com/AnswerDotAI/toolslm/pull/73)), thanks to [@KeremTurgutlu](https://github.com/KeremTurgutlu)


## 0.3.28

### New Features

- Use callable class docstring when `__call__` lacks one ([#71](https://github.com/AnswerDotAI/toolslm/issues/71))


## 0.3.27

### New Features

- Add dotted name support for resolving and calling methods on objects ([#70](https://github.com/AnswerDotAI/toolslm/issues/70))

### Bugs Squashed

- Add 'items' field to JSON schema for Gemini compatibility ([#68](https://github.com/AnswerDotAI/toolslm/pull/68)), thanks to [@PiotrCzapla](https://github.com/PiotrCzapla)


## 0.3.26

### New Features

- Add @llmtool decorators to inspecttools functions and improve type hints ([#67](https://github.com/AnswerDotAI/toolslm/issues/67))


## 0.3.25

### New Features

- Add inspecttools module for LLM symbol inspection ([#66](https://github.com/AnswerDotAI/toolslm/issues/66))
- Use `codesigs` for signatures ([#66](https://github.com/AnswerDotAI/toolslm/issues/66))


## 0.3.24

### New Features

- Add UnionType support to `get_schema` ([#65](https://github.com/AnswerDotAI/toolslm/issues/65))


## 0.3.23

### Bugs Squashed

- `get_schema` fails if return docment but no type ([#64](https://github.com/AnswerDotAI/toolslm/issues/64))


## 0.3.22

### New Features

- Add repo2ctx CLI command ([#63](https://github.com/AnswerDotAI/toolslm/issues/63))


## 0.3.21

### New Features

- Default `folder2ctx_cli` to current folder ([#62](https://github.com/AnswerDotAI/toolslm/issues/62))


## 0.3.20

### New Features

- Add return docments to schema ([#61](https://github.com/AnswerDotAI/toolslm/issues/61))


## 0.3.19

- line numbers support, raw cells, and expanduser for ~ paths


## 0.3.18

### New Features

- Add `sigs_only` ([#60](https://github.com/AnswerDotAI/toolslm/issues/60))


## 0.3.17

### New Features

- Add `ids` to ctx funcs ([#59](https://github.com/AnswerDotAI/toolslm/issues/59))


## 0.3.16

### Bugs Squashed

- missing import ghapi ([#58](https://github.com/AnswerDotAI/toolslm/issues/58))


## 0.3.14

### New Features

- Add `sym2{file,folder,pkg}ctx` ([#57](https://github.com/AnswerDotAI/toolslm/issues/57))


## 0.3.13

### New Features

- Much improved `repo2ctx` ([#56](https://github.com/AnswerDotAI/toolslm/issues/56))


## 0.3.11

### New Features

- Add `skip_hidden` ([#55](https://github.com/AnswerDotAI/toolslm/issues/55))


## 0.3.10

### New Features

- Add `evalable` to `get_schema` ([#54](https://github.com/AnswerDotAI/toolslm/issues/54))


## 0.3.9

### New Features

- Add `max_size` and `title` to `folder2ctx` et al ([#53](https://github.com/AnswerDotAI/toolslm/issues/53))


## 0.3.8

### New Features

- Add `repo2ctx` ([#52](https://github.com/AnswerDotAI/toolslm/issues/52))


## 0.3.7

### New Features

- Add `folder2ctx` `out` param ([#51](https://github.com/AnswerDotAI/toolslm/issues/51))


## 0.3.6

### New Features

- Automatically handle `{Path, bytes, Decimal, UUID}` in schemas ([#49](https://github.com/AnswerDotAI/toolslm/issues/49))
- Add schema to function capabilities ([#47](https://github.com/AnswerDotAI/toolslm/issues/47))

### Bugs Squashed

- fix line misalignment when code block is between headings ([#40](https://github.com/AnswerDotAI/toolslm/pull/40)), thanks to [@jackhogan](https://github.com/jackhogan)


## 0.3.4

### New Features

- Support notebook context ([#41](https://github.com/AnswerDotAI/toolslm/issues/41))
- Only add title when needed to schemas ([#39](https://github.com/AnswerDotAI/toolslm/issues/39))


## 0.3.2

### Breaking changes

- New combined API ([#38](https://github.com/AnswerDotAI/toolslm/issues/38))


## 0.3.1

### New Features

- Add `rm_fenced` ([#37](https://github.com/AnswerDotAI/toolslm/issues/37))

### Bugs Squashed

- Add edge case tests and fix them ([#36](https://github.com/AnswerDotAI/toolslm/issues/36))


## 0.3.0

### Breaking changes

- Remove object enumeration of tools ([#35](https://github.com/AnswerDotAI/toolslm/issues/35))


## 0.2.3

### New Features

- Handle list and dict args to `mk_ns` ([#34](https://github.com/AnswerDotAI/toolslm/issues/34))


## 0.2.2

### New Features

- Auto clean up bad param names in `call_func` ([#33](https://github.com/AnswerDotAI/toolslm/issues/33))

### Bugs Squashed

- python() function can't be used as a tool ([#32](https://github.com/AnswerDotAI/toolslm/issues/32))


## 0.2.1

### New Features

- Optionally dont raise error on `call_func` ([#31](https://github.com/AnswerDotAI/toolslm/pull/31)), thanks to [@erikgaas](https://github.com/erikgaas)
- dict support in `get_schema` ([#30](https://github.com/AnswerDotAI/toolslm/issues/30))


## 0.2.0

### Breaking changes

- Optional libs (http2text, beautifulsoup, llms_txt) are no longer automatically installed

### New Features

- Lazily load optional modules ([#29](https://github.com/AnswerDotAI/toolslm/issues/29))


## 0.1.3

### New Features

- Pass glb,loc to python ([#28](https://github.com/AnswerDotAI/toolslm/issues/28))

## 0.1.2

### New Features

- Adds `call_func_async` ([#27](https://github.com/AnswerDotAI/toolslm/pull/27)), thanks to [@mikonapoli](https://github.com/mikonapoli)
- Add arg ignore links ([#26](https://github.com/AnswerDotAI/toolslm/pull/26)), thanks to [@Isaac-Flath](https://github.com/Isaac-Flath)


## 0.1.1

### New Features

- Add arg ignore links ([#26](https://github.com/AnswerDotAI/toolslm/pull/26)), thanks to [@Isaac-Flath](https://github.com/Isaac-Flath)

### Bugs Squashed

- fix: prevent markdown heading detection inside code blocks ([#25](https://github.com/AnswerDotAI/toolslm/pull/25)), thanks to [@franckalbinet](https://github.com/franckalbinet)
- Fix markdown hierarchy parsing for arbitrary header levels ([#22](https://github.com/AnswerDotAI/toolslm/pull/22)), thanks to [@erikgaas](https://github.com/erikgaas)


## 0.1.0

### Breaking changes

- Replace `source` with `src` in context generation ([#17](https://github.com/AnswerDotAI/toolslm/issues/17))


## 0.0.8

### New Features

- Escape and print context in `folder2ctx` et al ([#16](https://github.com/AnswerDotAI/toolslm/issues/16))


## 0.0.7

### New Features

- Add `dict2obj` to `md_hier` funcs ([#15](https://github.com/AnswerDotAI/toolslm/issues/15))
- Migrate call_func from claudette to toolslm ([#14](https://github.com/AnswerDotAI/toolslm/pull/14)), thanks to [@ncoop57](https://github.com/ncoop57)
- Allow for getting schemas from nested structures ([#11](https://github.com/AnswerDotAI/toolslm/pull/11)), thanks to [@ncoop57](https://github.com/ncoop57)
- Allow for `sel` to select and wrap multiple element results ([#10](https://github.com/AnswerDotAI/toolslm/pull/10)), thanks to [@Isaac-Flath](https://github.com/Isaac-Flath)

### Bugs Squashed

- Using `get_schema` on class method results in type missing error ([#12](https://github.com/AnswerDotAI/toolslm/issues/12))


## 0.0.6

### New Features

- Add `read_docs` and `find_docs` ([#8](https://github.com/AnswerDotAI/toolslm/issues/8))


## 0.0.5

### Bugs Squashed

- XML tools assume all files have content ([#3](https://github.com/AnswerDotAI/toolslm/issues/3))


## 0.0.4

- Minor updates

## 0.0.2

- Rename project


## 0.0.1

- Initial alpha release
