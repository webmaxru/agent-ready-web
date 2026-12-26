# Changelog

All notable changes to *Agent-Ready Websites in Action* are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/) as read for a book (see [RELEASING.md](RELEASING.md)).

Each version is a Git tag `vX.Y.Z`. Its GitHub Release carries the PDF, the print PDF, the EPUB and the HTML edition built from that tag. The web edition shows this file as its release history and as the Atom feed `releases.xml`.

## [3.0.2] - 2026-12-26

Housekeeping with a source re-check, and the WebMCP revision the author asked for before this edition ships. No sentence of the argument changed, and every figure keeps the date it already carries.

### Changed

- The trailing blank line the V3 update left at the end of twenty-three files is gone. Whitespace only: no text in the manuscript changed.
- Every source cited in the thirteen chapter and appendix tables that back the manuscript was fetched again on 26 December 2026, 340 distinct URLs in all. All but thirteen answered a plain fetch, and each of the thirteen is explained in the row that cites it. The sixteen upstream sources the book tracks were checked to their current release or commit. Each chapter table gained one row recording what the check found, and each editorial log says the same.
- `checked_as_of` in `tools/book.json` is now 26 December 2026. The book's measurements keep their own dates: nothing was re-measured.
- Chapters 2 and 9 carry the WebMCP change of 24 December 2026. Chapter 9 says the draft renamed the API, sets out what the current text defines (`window.toolManager`, `ToolManager`, `waitForToolsUntil`, `ToolSource`, `execute()`), and states that Chrome still ships `document.modelContext` through Chrome 160, which is what the chapter's code and the demo run on; its warning, summary and footnote make the same distinction. Both chapters name the feature flag `WebMCP`, with `WebMCPTesting` kept as the older name, and the reference table in *About this book* and Appendix B's footnote give both draft revisions. No code sample changed and no measurement was touched.

### Recorded, not yet changed

- The MCP, WebMCP and x402 repositories each gained a commit after the ones the book cites (26, 24 and 23 December 2026). No dated specification revision changed, so no claim in the book is affected.

### Unchanged

- Every figure, table and demo measurement keeps its original date and reading.

## [3.0.1] - 2026-12-23

A data refresh of every figure the book traces to a live source, measured on 23 December 2026 instead of carried from 2 November. No structural change: the chapter set, the arguments and the examples stay.

### Changed

- Cloudflare Radar figures were re-read from the AI Insights page: the adoption widget's snapshot of 21 December 2026 (113,857 successfully scanned domains) and the seven-day traffic window to 23 December 2026. Tables 1.1 and 1.3, the crawl-to-refer ratios, the content-type shares and every place they repeat in Chapters 4, 5, 6, 8, 9 and 11 and in Appendix B carry the new readings and the new dates.
- The 403 share of responses to AI bots fell from 16% to 7.9%, the HTML share of what AI bots receive fell from 73.2% to 64.4%, and crawling declared as user action fell from 3.7% to 0.6%. Where a new figure weakens the point it supports, the text now says so instead of keeping the old number.
- DNS-AID, the Personal Agent Protocol file and WebMCP are presented as platforms shipping a check rather than authors adopting one, which is the shape their jumps show: DNS-AID from 0.72% to 6.1%, Personal Agent Protocol from 0.02% to 4.3%, WebMCP from 1.42% to 5.3%.
- isitagentready documents 24 checks, not 23; the new one is Search for Agents. The 44-site scan was re-run on the same set: 43 sites answered, one level changed (airbnb.com from Level 0 to Level 1), and the level distribution in Chapter 1 is now 35 sites at Level 0 or 1 and 8 at Level 4.
- Lighthouse 13.9.1 replaces 13.6.0 as the current release. The Agentic Browsing category still has seven audits and is still in the default configuration. Chapter 8's account of the legacy `ai-catalog.json` warning is rewritten: 13.9.1 warns only when the two locations serve different manifests. Chapter 5 gains the audit's new failure on an HTML response, and Chapter 4 the two directives added to the robots.txt safelist.
- On Chrome 159 the WebMCP audits no longer need the `WebMCPTesting` flag. Chapters 2 and 9 say so.
- Chapter 1's vercel.com example keeps the site and corrects the claim: it sits at Level 1 because its sitemap is missing, and Lighthouse 13.9.1 does not see the four WebMCP tools the scanner finds, which is exactly the overlap point that section makes.
- `checked_as_of` in `tools/book.json` is now 23 December 2026.

### Unchanged

- The demo measurements in Chapters 2, 3, 5, 8, 9 and 14 were made on 2 November 2026 with Chromium 156 and Lighthouse 13.6.0, and they keep that date and that version.

## [3.0.0] - 2026-12-23

The book now follows the V3 proposal that went to Manning: 14 chapters instead of 12, a subtitle for every chapter, the business case in Chapter 1, and a third check beside the two public graders. This is a restructure, not new research: every number keeps its 2 November 2026 date, and the sources were re-checked on 23 December 2026.

### Changed

- Chapter 12, "Testing and measuring in production", is now three chapters: Chapter 12, "Testing agent-readiness: checks that gate a merge, evals that give a rate", Chapter 13, "Measuring agent traffic and outcomes: who visits, what they get, what comes of it", and Chapter 14, "Evolving with the standards: a watch list, a roadmap and the book's own score". Each has its own opening, its own summary and its own validation table.
- Every chapter title carries the subtitle from the V3 table of contents, and the part pages name the layers each part builds.
- Chapter 1 has a new section, "What the work is worth, and when to close the door", with the business case, the evidence behind it and the case for restricting some visitors. "Two graders, two definitions" became "Three checks, three definitions", with "Your own agent" as the third check.
- Chapters 4, 5 and 8 report "What the checks say" instead of "What the graders see", and Chapter 9 measures with the two graders and your own agent. Each of those chapters now says what the third check adds, including the first agent run against the WebMCP tools and the tool-description fix it produced.
- Every chapter ends with a short checklist of what each role takes from it, which Appendix A collects by role.
- Cross-references, the reading paths in About this book, Appendix A and Appendix C follow the new 14-chapter numbering.
- Figures 12.4, 12.5 and 12.6 became 13.1, 13.2 and 14.1, and Listings 12.4 and 12.5 became 13.1 and 13.2, with their source files renamed.
- Chapter 9 follows Chrome's WebMCP API updates of 14 December 2026: the promise from `registerTool` (Chrome 151), `waitForToolsUntil` (160), the events on `document.modelContext` (156), `outputSchema` reaching agents (159), `executeTool` taking an object (155), the `Tool` interface with `source` instead of `window` (160), and the `untrustedContentHint`, `consequentialHint` and `debugging` annotations (149, 154, 156). The matching demos tests were updated with it.

### Fixed

- Chapter 6's summary listed five of its bullets twice.
- Table 12.1 was referred to in the text but missing; it is back, with the deterministic-versus-eval split it promises.
- Chapter 12's validation table is now three tables, one per chapter.

## [2.0.0] - 2026-11-05

### Added

- The manuscript of *Agent-Ready Websites in Action*, as listed in `manuscript/Book.txt`: a preface, About this book, 12 chapters in three parts (Seen and read, Letting agents act, Trust and production), appendices A–D (a checklist by role, files, headers and standards at a glance, pay per crawl and content licensing, a glossary and resources) and About the author. About 106,300 words, 37 figures, 358 pages in the PDF.
- Chapter 11, "Two ways to buy: in-page tools or a protocol checkout", on WebMCP tools and a UCP checkout side by side: which channel an agent should use, whether the human-in-the-loop guarantees carry over, and which record a dispute relies on. Thanks to Francesco Marinoni Moretto for the question.
- A validation table for every chapter and appendix (`validation/`, summarised in VALIDATION.md), with the source and retrieval date of every claim. A claim that could not be verified against a primary source is not in the book.
- The demos for every chapter in [webmaxru/agent-ready-web-demos](https://github.com/webmaxru/agent-ready-web-demos/releases/tag/v2.0.0) v2.0.0: Nordlys Cabins, made agent-ready one layer per chapter, with layer folders, tests and standalone demos numbered by chapter (Table 0.1 in About this book).
- The PDF (7 × 9.25 in), the paperback interior for KDP (7.5 × 9.25 in), the EPUB and the HTML edition.

## [1.0.0] - 2026-11-02

An earlier manuscript under the working title *The Agent-Ready Web*, kept at tag `v1.0.0`.
