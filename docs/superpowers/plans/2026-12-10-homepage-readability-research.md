# Homepage readability and research projects Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a 5-project Research section with per-project pages in EN and JA, and make the Hugo Academic home page easier to scan for researchers and hiring committees.

**Architecture:** Use Hugo Academic's built-in `portfolio` widget (card view) over `content/{en,ja}/project/<slug>/index.md`. Override styles in site-level `assets/scss/custom.scss` and leave the theme untouched. Content-list readability is markup only (`<strong>` titles). News moves to the existing archive page.

**Tech Stack:** Hugo 0.66.0 extended, Hugo Academic at submodule commit adb09f8, Netlify, Python 3 for checks.

**Spec:** `docs/superpowers/specs/2026-12-10-homepage-readability-research-design.md`

## Global Constraints

- Hugo 0.66.0 extended only. No theme or submodule upgrade. Don't edit `themes/`.
- Every content change goes into both `content/en/...` and `content/ja/...`.
- No existing publication or presentation entry may be dropped. Text with tags stripped must stay identical.
- Claims on project pages come only from his papers, the shared HBES slides, or the URLs in the spec table.
- Images only from CC-licensed arXiv versions or images he supplies. Otherwise the card has no image.
- Link colours must reach a WCAG contrast of ≥4.5:1 against the page background in both light and dark modes.
- Stage only `content/`, `assets/`, `docs/` paths by name. Never stage `.git-backup/` or `.git.broken-*`. Don't push until the user asks.

## Review Focus

- Dark mode: the theme toggles `body.dark`. Links and `strong` titles must stay readable there, not only in light mode → contrast test in Task 1 covers both.
- JA page: Japanese headings ("研究プロジェクト") and the JA project pages must render, and the JA cards must link to JA pages (`/ja/project/...`) → check in Task 4.
- Phone width (390px): two-column cards must stack and long titles must wrap without horizontal scroll → screenshot check in Task 5.
- Entries with nested quotes or links inside the title (e.g. Japanese 「…」 titles, `“…””` typo entries) must not get broken `<strong>` markup → the tag-balance test in Task 2.
- The "Earlier" news link must resolve in both languages (`/en/news/past/`, `/ja/news/past/`) → link check in Task 3.

---

## Build helper (used by every task)

`scripts/build_check.sh`: rsync the repo into `$SCRATCH/site` (excluding `.git`, `.git-backup`, `.git.broken-*` and `themes`), make sure `$SCRATCH/site/themes/academic` is a clone at adb09f8 and that `$SCRATCH/hugo/hugo` (0.66.0 extended) exists, run `hugo -d $SCRATCH/public`, and exit non-zero if the output contains `ERROR`. `SCRATCH` defaults to `/private/tmp/claude-501/s/852903275253/scratchpad`. Task 1 creates it.

### Task 1: Link contrast and list spacing (CSS)

**Files:**
- Create: `scripts/build_check.sh`, `scripts/check_contrast.py`
- Create: `assets/scss/custom.scss`

**Interfaces:**
- Produces: `scripts/build_check.sh` (exit 0 = build ok); CSS variables are not needed.

- [ ] **Step 1:** Write `scripts/check_contrast.py <fg_hex> <bg_hex>`. It prints the WCAG contrast ratio and exits 1 if the ratio is below 4.5. Test it: `python3 scripts/check_contrast.py 000000 ffffff` prints 21.0 and exits 0. `... 777777 888888` exits 1.
- [ ] **Step 2:** Read the background colours that the ocean theme actually renders from the built CSS (`$SCRATCH/public/css/*.css`): the body background in light mode and the `.dark` body background. Pick link colours and run the check script on both pairs. Each must exit 0.
- [ ] **Step 3:** Write `assets/scss/custom.scss` with these rules:
  - `a` uses the light-mode colour, and `body.dark a` the dark-mode colour.
  - `.home-section h3`, with `body.dark` taken into account, uses the body text colour, not grey.
  - `.home-section ol li, .home-section ul li { margin-bottom: .6rem; }`
  - `.home-section strong` gets weight 600.
- [ ] **Step 4:** Run `scripts/build_check.sh`. It must exit 0. Then grep the compiled CSS in `$SCRATCH/public/css/` for both link colours. Both must be found.
- [ ] **Step 5:** Commit `scripts/build_check.sh scripts/check_contrast.py assets/scss/custom.scss` with the message "Raise link contrast and list spacing".

### Task 2: Bold titles in publication and presentation lists

**Files:**
- Create: `scripts/bold_titles.py`, `scripts/check_text_unchanged.py`
- Modify: `content/en/home/publications.md`, `content/ja/home/publications.ja.md`, `content/en/home/presentations.en.md`, `content/ja/home/presentations.ja.md`

- [ ] **Step 1:** Write `scripts/check_text_unchanged.py <git_rev> <file>...`. For each file, strip all HTML tags and whitespace from the `<git_rev>` version and from the working copy, then compare. Exit 1 on any difference. It must also check that `<strong>` and `</strong>` counts match within every `<li>…</li>`.
- [ ] **Step 2:** Write `scripts/bold_titles.py <file>...`. In each `<li>`, wrap the first quoted title in `<strong>…</strong>`, keeping the quote characters outside the tag. Quoted means "…", “…”, or 「…」. Leave entries with no quoted title unchanged and print them.
- [ ] **Step 3:** Run it on the 4 files, then run `check_text_unchanged.py HEAD` on them. It must exit 0. Every `<li>` in the publication lists must contain exactly one `<strong>`; list any entry that doesn't.
- [ ] **Step 4:** Run `scripts/build_check.sh`. It must exit 0. Also `grep -c "<strong>" $SCRATCH/public/en/index.html` must be ≥ the number of publication `<li>` entries.
- [ ] **Step 5:** Commit the scripts and the 4 content files with the message "Bold titles in publication and presentation lists".

### Task 3: Shorter News, page order, remove Twitter embed

**Files:**
- Modify: `content/en/home/news.md`, `content/ja/home/news.ja.md` (move the 2023 and 2024 blocks out, `weight = 90`, replace the `~2021` link with an "Earlier" link to `/news/past/`, delete the `twitter-timeline` anchor and script)
- Modify: `content/en/news/past/index.md`, `content/ja/news/past/index.md` (insert the 2024 and 2023 blocks verbatim at the top)

- [ ] **Step 1:** Make the moves. Check that the union of the `- 20xx.` lines across home news and past news is unchanged compared with HEAD (`git show HEAD:<file>` diff, sorted line sets equal).
- [ ] **Step 2:** Run `scripts/build_check.sh`. It must exit 0. In `$SCRATCH/public/en/index.html`, `2024.12.14` and `twitter-timeline` must be absent and `2026.12.14` present. In `$SCRATCH/public/en/news/past/index.html` and the `ja` page, `2024.12.14` must be present.
- [ ] **Step 3:** Check the section order in the built EN and JA home pages. The order of `<section id=...>` must be: about, then projects (after Task 4), then publications, presentations, …, news last.
- [ ] **Step 4:** Commit the 4 content files with the message "Shorten News on home page, move 2023–2024 to archive".

### Task 4: Research projects (5 cards and pages, EN and JA)

**Files:**
- Modify: `content/en/home/projects.md`, `content/ja/home/projects.md`. Set `active = true`, `weight = 10`, `title = "Research"` and 「研究プロジェクト」 respectively, `view = 3`, `columns = "2"`, and remove the filter buttons.
- Create: `content/{en,ja}/project/{llm-social-learning,self-amending-llm-societies,life-and-agency,shimokita-college,morphogenesis-brain-geometry}/index.md` (10 files), plus `featured.png` where an allowed image exists.

**Interfaces:**
- Consumes: the slugs, titles, and sources in the spec table.
- Front matter keys: `title`, `summary`, `tags`, `date` (2026-12-05 down to 2026-12-01 in table order, so the cards sort in that order), `external_link = ""`, `image.caption`.

- [ ] **Step 1:** Draft the EN body for each project: 2–3 paragraphs and a "Related work" list of external DOI/arXiv/event links taken from `content/en/home/publications.md`. Then write the JA version of each with the same structure. Every sentence must trace to a listed source; keep a note of source → sentence for the user's review.
- [ ] **Step 2:** For each arXiv-backed project, check the licence on the arXiv abs page. If it is CC BY or CC BY-SA, take one figure from the source tarball, convert it to `featured.png` (≤1200px wide), and caption it with the paper and licence. Otherwise, no image.
- [ ] **Step 3:** Run `scripts/build_check.sh`. It must exit 0. In `$SCRATCH/public/en/index.html`, 5 `/en/project/<slug>/` links must appear in table order. In `$SCRATCH/public/ja/index.html`, 5 `/ja/project/<slug>/` links must appear. All 10 `$SCRATCH/public/{en,ja}/project/<slug>/index.html` files must exist.
- [ ] **Step 4:** Commit the 2 widget files and the `content/*/project/` folders with the message "Add Research section with five project pages".

### Task 5: Visual verification and hand-off

- [ ] **Step 1:** Serve `$SCRATCH/public`. With headless Chrome, take screenshots of `/en/` and `/ja/` at 1280 and 390px, once with `prefers-color-scheme` light and once dark, plus one project page per language.
- [ ] **Step 2:** Check the screenshots: no horizontal scroll at 390px, cards stack, links are clearly readable, the order is right.
- [ ] **Step 3:** Hand the user the screenshot paths and the project texts with the source notes. Don't push.

## Pending content (not blocking)

- RIKEN FY2026 Incentive Research Project grant line: add it to both awards files once the user supplies the project title. Use the format of the existing Grant entries: "April, 2026 / RIKEN Incentive Research Project: <title> 2,700,000JPY".
