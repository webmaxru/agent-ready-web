# Editorial log: Chapter 11 (v2.0.0 draft)

- Sources: v1 Chapter 14 (OAuth and delegated access, about 3.6k words kept), v1 Chapter 17 (consent, the human in the loop, telling the guest, about 2.4k kept) and v1 Chapter 12 (the agent-safe checkout and UCP in brief, about 1.3k kept). New: the opening roadmap, a bridge to consent, the section "Two ways to buy" (about 750 words), "This chapter covers" and the Summary. Total 9,381 words.
- Cut from v1 ch14: the API-key shortcut, the PKCE explainer kept but the CIMD example and the DCR history cut, the metadata and token-exchange listings, the command-line agent, the tests, the IdP checklist, most of Enterprise-Managed Authorization, the graders and the watch list.
- Cut from v1 ch17: the cast, most of GDPR (Articles 25, 6 and 22, the data inventory), cookie banners, the EU AI Act, the SDK code of request_booking (Listings 17.2-17.4), the consent record listing, the activity-page code and export, retention, the role checklists, the tests.
- Cut from v1 ch12: the protocol-by-protocol tour (Lodging draft, ACP, AP2, card networks, now in Appendix B), 402/x402/MPP (Appendix C), the commerce layer's hands-on and tests, the graders.
- The new section is built only on the verified rows of Tools, Not Clicks v2.1.0 (Chapter 16), written in fresh words, crediting Francesco Marinoni Moretto for the framing.
- Figures: 14.1 -> 11.1, 14.2 -> 11.2, 17.2 -> 11.3, 12.3 -> 11.4. Listings: 14.2 -> 11.1, 17.1 -> 11.2, 17.6 -> 11.3.

## v3.0.0 (2026-12-23)

- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.

## v3.0.1 data refresh (2026-12-23)

- Figures replaced with the readings taken on 23 December 2026. Validation row 141 records the claim, the sources and the date.
- Prose adjusted only where a number moved enough to change how the sentence reads; where the direction of the argument changed, the sentence now says what the new reading shows rather than keeping the old number.
- References to the offline web edition were left untouched, by the author's decision of 23 December 2026.

## v3.0.2 source re-check (2026-12-26)

- The trailing blank line the V3 update added to this file is removed. Whitespace only; no text changed.
- Sources re-checked: 89 URLs fetched; five exceptions, all explained (Radar pages refuse a bot fetch, gymshark's documented 404, an RFC index path used as shorthand). UCP still 2026-08-25; MCP and x402 gained commits after the cited ones with no change to the versions described.
- The WebMCP draft was republished on 24 December 2026 and its API is renamed (`window.toolManager`, `ToolManager`, `waitForToolsUntil`, `ToolSource`); `document.modelContext`, `getTools()` and the declarative `toolname` attributes are no longer in it. The chapter text still describes the 2 November draft and Chrome's implementation; the validation row added here records the change and leaves the prose for the next content update.
