# Validation report — Agent-Ready Websites in Action

This file records how the book was checked against the specifications, documentation and tools it describes. Each chapter gets one table: every factual statement, number, quote, listing and status claim, the source it was checked against (URL and retrieval date), and the outcome (confirmed, corrected in the text, or marked unverified). The tables are added as the chapters are written and checked.

## Version 3.0.1 (data refresh, 23 December 2026)

Every figure the book traces to a live source was re-measured on 23 December 2026 instead of being carried forward from 2 November: the Cloudflare Radar adoption snapshot of 21 December 2026 (113,857 successfully scanned domains) and the seven-day traffic window to 23 December 2026; the 44-site isitagentready scan, re-run on the same set (43 answered, one level changed); and the Lighthouse Agentic Browsing category on 13.9.1 in Chrome 159.0.8154.58, against the same public targets as in November. Each changed chapter's table gained one row recording that refresh, and each chapter's editorial log has a matching entry. Two readings moved enough to change how a sentence reads and the text now says so: the 403 share of responses to AI bots (16% to 7.9%) and the HTML share of what AI bots receive (73.2% to 64.4%). The demo measurements made on 2 November 2026 with Chromium 156 and Lighthouse 13.6.0 were not re-run and keep their dates and their version.

## Version 3.0.0 (structure revised 23 December 2026; sources checked 2 to 5 November 2026 and re-checked 23 December 2026)

The V3 restructure split the old Chapter 12 into three chapters (12, 13 and 14), so its table became three tables, and every chapter and appendix table gained one row recording the re-check of the upstream it depends on. That re-check, run on 23 December 2026, confirmed every cited source is still reachable and, where the source is versioned, recorded the current version: Lighthouse 13.9.1 (19 December 2026) against the 13.6.0 the book's runs used, the MCP repository at a commit of 22 December 2026 against the dated 2026-07-28 revision, WebMCP at a commit of 22 December 2026 and polyfill v0.2.2, Web Bot Auth at a commit of 20 December 2026, x402 at a commit of 22 December 2026, Playwright MCP v0.0.88, llms.txt last modified 21 December 2026, and the ARD manifest page last modified 17 December 2026. schema.org (v30.1) and UCP (v2026-08-25) are unchanged. Nothing in this version re-measured the book's data: every number remains the reading of 2 November 2026, and the text keeps its November 2026 dates. The next update should re-measure the Lighthouse category against 13.9.1 and the WebMCP and Web Bot Auth drafts as they stand in December.

Every number, date, version, quote and URL in the book has a row in its chapter's table, with the source and retrieval date. The "v1 row" column names the row a claim was first checked under at tag `v1.0.0` of this repository, for traceability. Claims that could not be verified were removed from the text together with their rows and footnotes, so no row in these tables is UNVERIFIED. Rows marked OPINION are the author's judgment, recommendations or the results of the author's own searches, and the text says so where it uses them.

| Table | Rows | Verified | Unverified | Opinion |
| --- | --- | --- | --- | --- |
| `validation/01-the-agent-ready-web.md` | 55 | 54 | 0 | 1 |
| `validation/02-your-first-agent-ready-page.md` | 41 | 40 | 0 | 1 |
| `validation/03-how-agents-see-a-page.md` | 44 | 41 | 0 | 2 |
| `validation/04-who-gets-in.md` | 88 | 81 | 0 | 7 |
| `validation/05-content-agents-can-read.md` | 44 | 42 | 0 | 2 |
| `validation/06-choosing-the-right-agent-interface.md` | 41 | 38 | 0 | 3 |
| `validation/07-designing-tools-agents-can-use.md` | 36 | 33 | 0 | 3 |
| `validation/08-server-side-tools-and-discovery.md` | 95 | 91 | 0 | 4 |
| `validation/09-in-page-tools-with-webmcp.md` | 59 | 55 | 0 | 4 |
| `validation/10-security-for-agent-facing-sites.md` | 37 | 35 | 0 | 2 |
| `validation/11-agents-acting-for-users.md` | 137 | 130 | 0 | 7 |
| `validation/12-testing-agent-readiness.md` | 54 | 52 | 0 | 2 |
| `validation/12-testing-and-measuring-in-production.md` | 130 | 122 | 0 | 8 |
| `validation/13-measuring-agent-traffic-and-outcomes.md` | 50 | 47 | 0 | 3 |
| `validation/14-evolving-with-the-standards.md` | 29 | 26 | 0 | 3 |
| `validation/appendix-a-checklist-by-role.md` | 12 | 1 | 0 | 0 |
| `validation/appendix-b-reference.md` | 55 | 23 | 0 | 0 |
| `validation/appendix-c-pay-per-crawl-and-licensing.md` | 31 | 29 | 0 | 2 |
| `validation/appendix-d-glossary-and-resources.md` | 28 | 0 | 0 | 0 |

Appendix A, B and D rows marked "as in v1" point to the chapter rows they summarise. Version 2.0.0 had 910 rows in 16 tables; version 3.0.0 has 926 rows in 18 tables, after the split of the Chapter 12 table and one re-check row per chapter and appendix.

## Sources

The primary sources, as named in the author's brief of 2 November 2026:

- isitagentready.com, its checks and its agent skills: <https://isitagentready.com/>
- Cloudflare's agent-readiness post: <https://blog.cloudflare.com/agent-readiness/>
- Cloudflare Radar, adoption of AI agent standards: <https://radar.cloudflare.com/ai-insights#adoption-of-ai-agent-standards>
- Chrome's agent-ready toolkit: <https://developer.chrome.com/blog/agent-ready-toolkit>
- Lighthouse Agentic browsing scoring: <https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring>

The specifications and documentation behind each layer (HTML and ARIA, schema.org, llms.txt, robots.txt and Content Signals, the Model Context Protocol, WebMCP, OAuth, Web Bot Auth, ARD, Agent Skills and the others) are listed in each chapter's table with the version or date that was read.

## How a chapter is checked

1. Every claim about a standard is compared with the current text of the standard or its editor's draft, and the draft date is recorded.
2. Every number (adoption figures, scores, version numbers) is traced to the page that publishes it, with the retrieval date. A number without a source is removed or marked unverified in the text.
3. Every listing is byte-identical to a file in [webmaxru/agent-ready-web-demos](https://github.com/webmaxru/agent-ready-web-demos), whose tests run in that repository's CI, or is marked as an excerpt.
4. Every scanner result shown in the book (isitagentready.com, Lighthouse) is re-run on the demo it describes, and the tool version is recorded.
5. The web edition is checked with the same tools: see [AGENT-READY.md](AGENT-READY.md).

## Unverified

None. A claim that could not be checked against a primary source was removed from the book.

## v3.0.2 source re-check (2026-12-26)

No figure was re-measured for this edition, so every number in the book keeps the date it already carries. What was checked again is where the numbers and the claims come from. Every source cited in the thirteen chapter and appendix tables that back the manuscript was fetched on 26 December 2026, 340 distinct URLs in all: all but thirteen answered a plain fetch, and each of the thirteen is explained in the row that cites it (POST-only endpoints, analytics pages that refuse a bot fetch, the private editorial repository, and gymshark.com's `/.well-known/ucp`, which row 133 of Chapter 11 already records as a 404). The sixteen upstream sources the book tracks were checked to their current release or commit with `tools/check_upstream.py`. Every chapter table gained one row recording what that check found.

One finding changes what the book says and is recorded rather than acted on: the WebMCP Draft Community Group Report was republished on 24 December 2026 with the API renamed to `window.toolManager` and a `ToolManager` interface, and the `document.modelContext`, `getTools()` and declarative `toolname` surface the book describes is no longer in it. Chapters 2 and 9 still describe the 2 November draft and Chrome's implementation, and their new rows say so. Rewriting them is the next content change, not this edition.

## Chapter tables

One section per manuscript file, in `Book.txt` order.
