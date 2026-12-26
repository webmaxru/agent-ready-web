# Editorial log: Chapter 7, Designing tools agents can actually use (v2)

- Sources: v1 Chapter 10 (8,953 words) plus v1 Chapter 16 "Threat-modelling Nordlys Cabins" and "Authorization lives in code" (condensed to about 650 words, new section "A first threat model"). Result: 8755 words incl. code and notes.
- Reframed for v2 order: tool design now comes before the API, MCP and WebMCP chapters, so references to them are forward ("which Chapter 8 builds"). The layer note says the demos keep v1 layer numbers.
- Figures kept: 10.1 -> 7.1, 10.2 -> 7.2. Table 10.1 -> 7.1.
- Listings kept: 10.2 -> 7.1, 10.3 -> 7.2, 10.4 -> 7.3, 10.6 -> 7.4, 10.7 -> 7.5, 10.8 -> 7.6. Cut: 10.1 (the "before" availability tool, now described in one sentence) and 10.5 (error code table, described in prose). Two command blocks and the error comparison block kept as in v1.
- Cut: tool-name prefixes and namespacing paragraph, the result size habit (25,000 tokens), the "people read descriptions too" note, the fingerprint idea for retries, the role-by-role list, the mock-model sentence.
- Removed the v1 UNVERIFIED claim about OpenAI's 64-character limit. The names rule now rests only on the verified rows (both APIs refused dots on 2 November 2026, v1 ch10 #11 and #12).
- New section built only from v1 ch16 rows #15, #16, #17, #18, #25 and from the v1 ch10 find_booking listing (owner checks). Policy table (v1 Listing 16.1) left to Chapter 10.
- Footnotes ch07-1 to ch07-16.
- Unverified: none.

## v3.0.0 (2026-12-23)

- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.

## v3.0.2 source re-check (2026-12-26)

- The trailing blank line the V3 update added to this file is removed. Whitespace only; no text changed.
- Sources re-checked: 16 URLs fetched and every one answered. MCP's latest commit is 26 December, later than the one cited, with no change to the dated specification revision.
- The WebMCP draft was republished on 24 December 2026 and its API is renamed (`window.toolManager`, `ToolManager`, `waitForToolsUntil`, `ToolSource`); `document.modelContext`, `getTools()` and the declarative `toolname` attributes are no longer in it. The chapter text still describes the 2 November draft and Chrome's implementation; the validation row added here records the change and leaves the prose for the next content update.
