# Editorial log: Chapter 10 (v2.0.0 draft)

- Source: v1 Chapter 16, condensed by cutting whole paragraphs and listings (9,186 -> 7,700 words). Kept sentences unchanged apart from chapter, figure and listing numbers.
- Cut: the team-audience paragraph, the Anthropic and OpenAI vendor paragraphs (Chrome and the WebMCP spec stay), the scanner caveats, Chrome's character budgets, the owner-rule tests (v1 Listing 16.8), the deny-by-default test (v1 Listing 16.10), the SDK confused-deputy note, and the closing grader remark.
- New: the opening paragraph, rewritten for the v2 order (Chapter 4 before this chapter, Chapter 11 after it). Cross-references were re-pointed: v1 ch14 and ch17 are now Chapter 11, ch15 is Chapter 4, ch19 is Chapter 12.
- Figures: 16.1 -> 10.1, 16.2 -> 10.2. Listings: 16.1-16.7 -> 10.1-10.7, 16.9 -> 10.8, 16.11 -> 10.9, 16.12 -> 10.10. Tables: 16.1 -> 10.1, 16.2 -> 10.2.

## v3.0.0 (2026-12-23)

- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.

## v3.0.2 source re-check (2026-12-26)

- The trailing blank line the V3 update added to this file is removed. Whitespace only; no text changed.
- Sources re-checked: 29 URLs fetched; the arXiv abstract page returned no text to the fetcher. MCP moved to a later commit with no change to the dated revision.
- The WebMCP draft was republished on 24 December 2026 and its API is renamed (`window.toolManager`, `ToolManager`, `waitForToolsUntil`, `ToolSource`); `document.modelContext`, `getTools()` and the declarative `toolname` attributes are no longer in it. The chapter text still describes the 2 November draft and Chrome's implementation; the validation row added here records the change and leaves the prose for the next content update.
