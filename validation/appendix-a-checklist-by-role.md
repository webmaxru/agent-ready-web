## Appendix A: Agent-readiness checklist by role

Carried from the v1 Appendix A validation table (2026-11-02) for the v2 condensation, 2026-11-04. Chapter numbers re-pointed to v2.

| # | Claim / API / listing (short) | Status | Source URL | Retrieved | Note | v1 row |
|---|---|---|---|---|---|---|
| 1 | Twelve-item minimum: items map to checks robotsTxt, robotsTxtAiRules, contentSignals, sitemap, markdownNegotiation, linkHeaders (L1–L3) and LH agent-accessibility-tree, cumulative-layout-shift, llms-txt | as in v1 (the v1 table has no status column) | https://isitagentready.com/llms-full.txt ; https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring (R1 §1, §5) | 2026-11-02 |  | v1 appA #1 |
| 2 | Level rules quoted (L1 2 of 3 … L3 markdown negotiation) | as in v1 (the v1 table has no status column) | https://isitagentready.com/llms-full.txt (R1 §1) | 2026-11-02 |  | v1 appA #2 |
| 3 | vercel.com ships Markdown negotiation, API catalog, OAuth discovery, Agent Skills, ARD and is L1 only because Content Signals missing | as in v1 (the v1 table has no status column) | R1 headline 5 / FACTS.md headline 5 (scan 2026-11-02; private/analytics/isitagentready-scans-2026-11-02) | 2026-11-02 |  | v1 appA #3 |
| 4 | Every real site in the Lighthouse runs failed link-name | as in v1 (the v1 table has no status column) | R1 §5 local runs; Chapter 3 text ('discernible text') | 2026-11-02 |  | v1 appA #4 |
| 5 | WebMCP audits need Chrome 150+ and OT or testing flag; N/A otherwise | as in v1 (the v1 table has no status column) | https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring (R1 §5) | 2026-11-02 |  | v1 appA #6 |
| 6 | Google: llms.txt and Markdown neither help nor hurt Search | as in v1 (the v1 table has no status column) | FACTS.md headline 7 (Google Search guidance updated 2026-07-10) | 2026-11-02 |  | v1 appA #7 |
| 7 | MCP 2026-07-28 stateless; Mcp-Method/Mcp-Name | as in v1 (the v1 table has no status column) | https://modelcontextprotocol.io/specification/2026-07-28/changelog (R3 1.1–1.5) | 2026-11-02 |  | v1 appA #8 |
| 8 | CIMD recommended, DCR deprecated, resource indicators required | as in v1 (the v1 table has no status column) | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization (R3 2.5, 2.10, 2.14) | 2026-11-02 |  | v1 appA #9 |
| 9 | Web Bot Auth: verify, don't sign; directory only checked for sites that send requests | as in v1 (the v1 table has no status column) | https://blog.cloudflare.com/agent-readiness/ (R3 5.20; FACTS R3 #6) | 2026-11-02 |  | v1 appA #10 |
| 10 | Schema Markup Validator / Rich Results Test usage | as in v1 (the v1 table has no status column) | Chapter 5; https://validator.schema.org ; https://search.google.com/test/rich-results (both 200 today) | 2026-11-02 |  | v1 appA #11 |
| 11 | Every other item: taught in the chapter named in its row | as in v1 (the v1 table has no status column) | Chapters 2–20 as drafted on 2026-11-02 (cross-checked by grep for each term) | 2026-11-02 | Chapters re-pointed to v2 | v1 appA #12 |
| 12 | v3.0.0 re-check, 2026-12-23: The isitagentready documentation is reachable with 23 checks and the level ladder as the checklist quotes them. The chapter's claims keep their November 2026 dates; nothing in this change re-measured the book's data. | VERIFIED | https://isitagentready.com/llms-full.txt | 2026-12-23 | added for the v3.0.0 restructure | - |

