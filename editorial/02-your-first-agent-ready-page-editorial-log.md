# Chapter 2 editorial log (v2)

- Sources: v1 ch2 (7,628 words), v1 ch19 "Hands-on: a log classifier" and "The report" (for the new section "A first look at your own logs").
- Result: 7,244 words (budget 6,900, range 6,210-7,245).
- Figures kept: 2.1 -> 2.1, 2.2 -> 2.2 (no chapter text inside the SVGs).
- Listings: 2.1 -> 2.1, 2.2 -> 2.2, NEW 2.3 (contiguous first table of v1 Listing 19.3, byte-identical), 2.3 -> 2.4, 2.4 -> 2.5, 2.5 -> 2.6. Tables 2.1 and 2.2 unchanged.
- Cut: "Five fixes" down to three (aria-label instead of a visible label, and client-only rendering, which now lives in Chapter 3's rendering section), the baseline scanner output shortened to its first nine checks plus summary (said in the text), detail in the date-field experiment, the screenshot-agent and real-agent paragraphs, "A first pass on your own site" from five steps to four.
- New: "A first look at your own logs" (~330 words, Listing 2.3), built only from v1 ch19 outputs and rows (#1, #16, #40).
- Cross-references re-pointed: Chapter 17 -> 11, Chapter 18 -> 12.
- Unverified: nothing new.

## v3.0.0 (2026-12-23)

- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.
- The log classifier is now in `chapters/13-measuring-agent-traffic/` of the demos repository, and the chapter says so.

## v3.0.1 data refresh (2026-12-23)

- Figures replaced with the readings taken on 23 December 2026. Validation row 41 records the claim, the sources and the date.
- Prose adjusted only where a number moved enough to change how the sentence reads; where the direction of the argument changed, the sentence now says what the new reading shows rather than keeping the old number.
- References to the offline web edition were left untouched, by the author's decision of 23 December 2026.

## v3.0.2 source re-check (2026-12-26)

- The trailing blank line the V3 update added to this file is removed. Whitespace only; no text changed.
- Sources re-checked: 17 URLs fetched; one is a POST-only endpoint. Lighthouse still 13.9.1.
- The WebMCP draft was republished on 24 December 2026 and its API is renamed (`window.toolManager`, `ToolManager`, `waitForToolsUntil`, `ToolSource`); `document.modelContext`, `getTools()` and the declarative `toolname` attributes are no longer in it. The chapter text was left as it was in that pass; the revision that followed is recorded below.

## v3.0.2 WebMCP revision (2026-12-26)

- The author approved updating WebMCP before 3.0.2 ships and asked for the changes on Chrome's WebMCP API updates page to be implemented.
- Both Lighthouse commands and the DevTools instruction now pass `--enable-features=WebMCP`, which current Chromium builds accept, with `WebMCPTesting` kept as the name older builds use so a reader on Chrome 156 is not stuck.
- The tool code needed no change: `getTools()` and `executeTool(object, { signal })` are what Chrome 155 and later ship, and Chapter 9 describes the draft's `window.toolManager` rename.
