# Editorial log: Chapter 9, In-page tools with WebMCP (v2)

- Sources: v1 Chapter 9 (9,372 words) plus v1 Chapter 13 "Revisiting the decision" (re-pointed to Chapter 6, with a short Nordlys verdict built from rows v1 ch9 #40, #56 and v1 ch13 #31, #41). Result: 7391 words incl. code and notes.
- Figures kept: 9.1 -> 9.1 (caption and SVG labels re-pointed: API and MCP now Chapter 8, OAuth Chapter 11), 9.2 -> 9.2. Cut: 9.3 (which tools exist where, explained in prose).
- Listings kept: 9.1 -> 9.1, 9.3 -> 9.2, 9.5 -> 9.3, 9.7 -> 9.4, 9.8 -> 9.5. Cut: 9.2 (the CSS, described in prose), 9.4 (fetch helper, described), 9.6 (get_cabin_details, described), 9.9 (CDP test helper, described). The generated-schema JSON example is now prose. Feature-detection one-liner and test commands kept.
- Cut that a v1 reader might miss: the TAG comment detail (one sentence kept), the MCP-B polyfill packages, cross-origin iframe opt-ins (allow="tools", exposedTo, fromOrigins), chrome-devtools-mcp, "since Chrome 153" unregistering, the separate-endpoints-versus-API argument, the role-by-role list.
- No "Agent Skills" or ARD here (they are in Chapter 8). "Tools, Not Clicks" is pointed to for depth, as in v1.
- Footnotes ch09-1 to ch09-21.
- Unverified: none. v1 ch9 #42 (Nordlys passes isitagentready webMcp) stays OPINION and is hedged in the text ("reasoning rather than a scan").

## v3.0.0 (2026-12-23)

- WebMCP refreshed to Chrome 160 (December 2026) against Chrome's "WebMCP API updates" page of 14 December 2026: the API-surface paragraph now carries the promise from Chrome 151, `waitForToolsUntil` from 160 and the events moving to `document.modelContext` in 156; the outputSchema paragraph says Chrome 159 started passing it to agents; the SPA paragraph adds `waitForToolsUntil` for async route tools; the testing paragraph records Chrome 155 (executeTool takes an object) and Chrome 160 (Tool interface: `source` instead of `window`, no `JSON.stringify`, no `structuredClone`); the annotations bullet gains `untrustedContentHint`, `consequentialHint` and `debugging`; the status bullet is dated December 2026. The section heading and the chapter-covers bullet moved from November to December 2026 for the same reason.
- The matching demos change is in `nordlys-cabins/tests/ch09-webmcp.spec.js`: the call helper passes an object and accepts a string or a value back, and the version-specific outputSchema test now records the browser's shape instead of asserting Chromium 156's. The tool code in `public/tools.js` needed no change: it already used `document.modelContext`, awaited `registerTool`, took `(input, { signal })` and declared `outputSchema`.


- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.
- "Measuring with Lighthouse and isitagentready" became "Measuring with the two graders and your own agent", with a new subsection on the agent run against the page tools, the confirmation it stopped at, and the `search_cabins` description it fixed.

## v3.0.1 data refresh (2026-12-23)

- Figures replaced with the readings taken on 23 December 2026. Validation row 59 records the claim, the sources and the date.
- Prose adjusted only where a number moved enough to change how the sentence reads; where the direction of the argument changed, the sentence now says what the new reading shows rather than keeping the old number.
- References to the offline web edition were left untouched, by the author's decision of 23 December 2026.
