# Homepage readability and research projects — design

Date: 2026-12-10. Site: Hugo 0.66.0 + Hugo Academic (submodule pinned at adb09f8), deployed by Netlify from `master`.

## Intent

The main visitors are researchers and hiring committees who come to check Kazuya Horibe's track record. Within about 30 seconds they should be able to tell what he works on and find his publications. Today the page is hard to read: links are low-contrast in the dark theme, a long news list (2023–2026) sits above the publications, and publication entries are dense blocks. Two goals:

1. Add a Research section with one short page per project.
2. Make the existing page easier to scan.

## Goals

- Show a Research section near the top of the home page: 5 project cards, each linking to a short project page. Provide it in EN and JA.
- Order the home page so the record comes first: Biography → Research → Publications → Presentations → (existing Arts 25 / Work & Teaching 30 / Awards 40 / Slides 45, unchanged) → News last.
- Raise readability: higher link contrast in both light and dark modes, bold publication titles, more spacing between list items, and a shorter News section.

## Non-goals

- Switching themes or upgrading Hugo or the theme submodule.
- Rewriting the Biography, Education, or Interests text. The user hasn't asked for this. It is flagged separately.
- Changing navigation menus, fonts, or the colour theme ("ocean").

## Anti-goals (count as failure even if the build succeeds)

- Any research claim on a project page that is not backed by his papers or the public pages he pointed to.
- Breaking the JA site or leaving EN and JA out of sync.
- Hiding or dropping any existing publication or presentation entry.
- Using images whose reuse rights are unclear, such as photos owned by Shimokita College.

## Approaches considered

1. **Theme's built-in Projects (portfolio widget, card view) with one page per project.** This was picked by the user. It reuses the theme's existing mechanism (`content/home/projects.md` is already present but set to inactive), gives each project a link that can be shared, and allows a figure per project.
2. A text-only "Research" block on the home page with no project pages. It is faster to build, but has no figures and no per-project links.
3. Moving to a newer theme (Wowchemy/HugoBlox). Rejected: it means a Hugo upgrade and a high chance of breaking the page, for no readability gain that CSS can't deliver.

## Design

### Research projects (decided with the user: 5 projects)

| slug | EN title (working) | Basis |
|---|---|---|
| `llm-social-learning` | Social learning and cooperation in LLM agents | HBES 2026 talk; JSAI 2025/2026; arXiv 2608.04507 |
| `self-amending-llm-societies` | Rule-making and governance in self-amending LLM societies | GECCO '25 Companion; arXiv 2605.17510 |
| `life-and-agency` | Theory of life-likeness and agency | arXiv 2512.06771 (ASSC 29 poster); Evolvable Chemotons (ALIFE 2025 LBA); Particle Lenia (ALIFE 2023); Mortal agents (NeurIPS 2024 WS); Active-inference swarm (ALIFE 2025) |
| `shimokita-college` | Co-evolution of individuals and rules in a residential community (Shimokita College) | https://note.com/shimokita_col/n/n5c0d5c8a8725 (2026-04-16; he is a college tutor, cohort 2, and has done fieldwork as a resident since 2024-04); https://shimokita.college/news/qh0tc4G0 (Osaka Univ. dialogue-robot experiment, 2026-03-30 to 05-14, KAKENHI 26K21775). Related-work links go to these two pages, since there's no publication yet. |
| `morphogenesis-brain-geometry` | Morphogenesis and the geometry of the brain (PhD-era work) | Chaos 2019; Cerebral Cortex 2023; GPEM 2022; EuroGP 2021 |

- Files: `content/{en,ja}/project/<slug>/index.md`, plus `featured.(png|jpg)` where an image is available.
- Front matter: `title`, `summary` (one line, shown on the card), `tags`, `date` (used only for ordering; set so the cards appear in the table order above), `image.caption` with the figure source.
- Body: 2–3 short paragraphs (the question, the approach, what was found or is ongoing), then a "Related work" list. Its links point to the external DOI/arXiv/event URLs already used on the publication list, so the home-page lists don't need anchors (my call). Allowed sources for claims: his papers (full text), the talk slides he shared, and the public pages listed in this table (my call). Collaborators are named only as they appear on the papers or public pages.
- Home widget: activate `content/{en,ja}/home/projects.md`, title "Research" / 「研究プロジェクト」, `view = 3` (cards), `columns = "2"`, no filter buttons, weight 10.

### Images (my call)

- Use figures only where reuse is clearly allowed: CC-licensed arXiv versions of his papers, or images he supplies. Don't take figures from publisher-copyrighted versions (Chaos/AIP, Cerebral Cortex/OUP, GPEM/Springer). One per project, cropped to a wide aspect. Record the source and licence in the caption.
- For Shimokita College, don't use the college's photos. Leave the card without an image unless the user supplies one. The same applies to any project without a suitable figure.

### Readability (my calls)

- `assets/scss/custom.scss` (site-level override; the theme is untouched):
  - Links: darker blue in light mode, lighter blue in dark mode (`.dark` body class), with WCAG AA contrast (≥4.5:1) against each background.
  - Section headings (`h3` in widgets): normal text colour instead of grey.
  - `ol`/`ul` items in custom widgets get `margin-bottom: .6rem`.
- Publication and presentation entries: wrap each title in `<strong>`. This is a markup-only change; the text stays exactly the same.
- News: the home page keeps 2026 and 2025. Entries for 2023–2024 move to the existing archive page `content/{en,ja}/news/past/index.md` (above the pre-2021 entries), and the home page links to it as "Earlier". The broken Twitter embed ("Tweets by khoribe3" renders only as a link) is removed.
- Weights: about 2, projects 10, publications 15, presentations 20, others unchanged, news 90.

### Verification

- Build with Hugo 0.66.0 extended against the pinned theme commit. Recipe: download hugo_extended_0.66.0_macOS-64bit into the scratchpad; rsync the site there, excluding .git, .git-backup and .git.broken-*; clone gcushen/hugo-academic and check out adb09f8 as themes/academic; run hugo. Expect 0 errors.
- Take headless Chrome screenshots of `/en/` and `/ja/` at 1280px and 390px, in both light and dark modes. Check the order, the cards, and link contrast.
- Diff the publication lists before and after with tags stripped. The text must be identical apart from the moved news.

### Rollout

- Push to `master` only after the user has reviewed the screenshots and the project texts (EN and JA). Push only when the user asks.
- Commits stage only `content/`, `assets/` and `docs/` paths, named explicitly. Never stage `.git-backup/` or `.git.broken-*` (my call).
- If the Shimokita card can't be sourced in time, ship 4 cards and add it later; readability changes don't wait on it (my call).

## Left to the builder

- The exact hex values for the link colours, as long as they meet the contrast target.
- Card image crop and size.
- The exact wording of the project summaries, which the user reviews before publishing.

## Open questions for the user

- Add KAKENHI 26K21775 to the Grants list? It is cited on the Shimokita College page, but the role and amount are unknown.
- The Biography is unchanged since 2021 (e.g., "Special Postdoctoral Researchers"). Update it in a later pass?
