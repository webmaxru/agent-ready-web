# Chapter 5 editorial log (v2)

- Sources: v1 ch5 (9.5k words, structured data) and v1 ch6 (9.3k words, agent-readable content), merged.
- Result: 7381 words (budget 7,900, range 7,110-8,295).
- Figures kept: 5.1 -> 5.1 (cabin graph), 5.3 -> 5.2 (three levels of checking), 6.1 -> 5.3 (one URL, two representations). Cut: 5.2 (one data source, many representations), 6.2 (token chart, Table 5.2 carries the numbers), 6.3 (how an agent finds content). Image lines converted to the "Figure N.M — Caption" form, duplicate bold caption lines dropped.
- Listings kept: 5.3 -> 5.1 (JSON-LD output), 5.5 -> 5.2 (parity test), 6.1 -> 5.3 (negotiate.js), 6.5 -> 5.4 (llms.txt output). Cut: 5.1 graph.js, 5.2 index.js, 5.4 schema-check.js, 5.6 NLWeb, 6.2 wiring, 6.3 Markdown renderer, 6.4 negotiation test, 6.6 llms.txt test (all described in prose).
- Tables: 5.1 -> 5.1 (who reads JSON-LD), 6.4 -> 5.2 (token sizes), 6.5 -> 5.3 (graders). Cut: 5.2 (facts in page vs JSON-LD), 5.3 (types per page), 5.4 (structured data in graders, now prose), 6.1 (three ways), 6.2 (Checkly agents, now prose).
- Cut: NLWeb section and its hands-on (NLWeb stays only as a row in Table 5.1), "One model, many layers", "What to mark up first", Google vacation rental partner details, the provider/parentOrganization anecdote kept, schema-dts, CMS/commerce paragraphs (one sentence left), Search Central llms.txt 404 story, Mueller/Illyes quotes, SE Ranking, SEJ, llms.txt for bigger sites (one sentence), Atom vs RSS, unregistered rel=sitemap, "Common mistakes" list, both role checklists.
- New: nothing beyond linking sentences. The Markdown for Agents Content-Signal warning moved here from v1 ch4.
- Unverified: v1 ch5 #7 (Bing statement via SEO press) and #8 (OpenAI commerce feeds, snippet only) keep their v1 status and hedges.

## v3.0.0 (2026-12-23)

- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.
- "What the graders see" became "What the checks say", with a closing paragraph on the third check: ask your own agent a question only the markup answers, and see whether it quotes the page or invents an answer.

## v3.0.1 data refresh (2026-12-23)

- Figures replaced with the readings taken on 23 December 2026. Validation row 46 records the claim, the sources and the date.
- Prose adjusted only where a number moved enough to change how the sentence reads; where the direction of the argument changed, the sentence now says what the new reading shows rather than keeping the old number.
- References to the offline web edition were left untouched, by the author's decision of 23 December 2026.

## v3.0.2 source re-check (2026-12-26)

- The trailing blank line the V3 update added to this file is removed. Whitespace only; no text changed.
- Sources re-checked: 32 URLs fetched; three exceptions (a private repository, a Radar anchor, a JavaScript validator page). schema.org still v30.1, llms.txt unchanged since 21 December, Lighthouse still 13.9.1.
