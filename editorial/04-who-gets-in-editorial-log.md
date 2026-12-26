# Chapter 4 editorial log (v2)

- Sources: v1 ch4 (9.3k words) and v1 ch15 (8.9k words) minus "Pay per crawl, HTTP 402 and licensing", merged into one chapter.
- Result: 8302 words (budget 7,900, range 7,110-8,295).
- Figures kept: 4.1 -> 4.1, 4.3 -> 4.2, 15.2 -> 4.3, 15.3 -> 4.4. Cut: 4.2 (ladder of controls, now prose), 15.1 (three questions, now prose).
- Listings kept: 4.3 -> 4.1 (generated robots.txt), 15.1 -> 4.2 (signed request), 15.2 -> 4.3 (identity.js), 15.9 -> 4.4 (RateLimit response). Cut: 4.1 policy.js, 4.2 robots.js generator (the map asked for the generator listing; it was cut for the word budget and described in prose, its output kept), 4.4 sitemap.js, 4.5 layer index.js, 4.6 test, 15.3 verify.js, 15.4 directory.js, 15.5 rdns.js, 15.6 ratelimit.js, 15.7 middleware, 15.8 signer.mjs, and the signing-agent run command.
- Tables: 4.2 -> 4.1 (AI user agents, three Mistral rows cut), 4.4 -> 4.2 (Google controls), 4.5 -> 4.3 (graders). Cut: 4.1 (who decides, now one paragraph), 4.3 (Content Signals vs aipref).
- Cut to Appendix C (lead): TDMRep and the European legal angle, pay per crawl, HTTP 402, RSL, TollBit. One Note points to Appendix C.
- Cut: crawl-to-refer (ch1 has it), "Dead ends to skip", Bytespider, ai.robots.txt, Cloudflare Markdown for Agents Content-Signal warning (belongs to ch5), RFC 9421 explainer, jafar draft, body and nonce limits, the operator tip, both role checklists, "What to watch", the ARD/Agentmap aside.
- New: "made from your own logs" paragraph (points to the ch2 log run and Chapter 12). The Level 5 remark from v1 ch15 ("Nordlys can reach Level 5") was dropped because it contradicts v1 ch13 (Nordlys stops at Level 4), which v2 ch1 follows.
- Unverified: nothing new.

## v3.0.0 (2026-12-23)

- Retitled with the V3 subtitle, so the chapter title matches the V3 table of contents.
- Cross-references follow the 14-chapter structure: what was Chapter 12 is now Chapter 12 (testing), Chapter 13 (measuring) and Chapter 14 (the standards, the roadmap and the case study).
- Added the closing checklist of what each role takes from the chapter; Appendix A collects the same lists by role.
- One row added to the validation table recording the 23 December 2026 re-check of the upstream this chapter depends on; no claim was re-measured.
- "What the graders see" became "What the checks say", and the section now ends with what the third check adds here: an agent acting for a guest should still get in after the policy change, and a 403 for that visitor is a blocked customer.

## v3.0.1 data refresh (2026-12-23)

- Figures replaced with the readings taken on 23 December 2026. Validation row 89 records the claim, the sources and the date.
- Prose adjusted only where a number moved enough to change how the sentence reads; where the direction of the argument changed, the sentence now says what the new reading shows rather than keeping the old number.
- References to the offline web edition were left untouched, by the author's decision of 23 December 2026.

## v3.0.2 source re-check (2026-12-26)

- The trailing blank line the V3 update added to this file is removed. Whitespace only; no text changed.
- Sources re-checked: 53 URLs fetched; three exceptions, none a lost source (a malformed citation in a note, a private repository, a Radar anchor). Web Bot Auth still at its 20 December commit, Lighthouse still 13.9.1.
