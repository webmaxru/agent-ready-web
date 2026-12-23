# Chapter 14: Evolving with the standards: a watch list, a roadmap and the book's own score

This chapter covers

- How each standard this book depends on actually moves, and what to version
- A watch list you can keep without chasing every draft
- A four-quarter agent-readiness roadmap for a team
- The web edition of this book, scored by both graders and by its own agent
- Where this is heading

Chapter 12 kept the site working and Chapter 13 told you what it does. This short closing chapter is about the ground moving underneath both. Every standard in this book is young, still a draft, or changing on a dated schedule: MCP publishes dated revisions, WebMCP is in a Chrome origin trial, the IETF Web Bot Auth and AI Preferences drafts move between meetings, and the commerce protocols change fastest of all. A team that finishes the work and stops looking will be out of date within a year, and a team that chases every draft will never finish anything.

So this chapter is deliberately short. It gives you a way to watch the standards that matter to you, a roadmap for a team over four quarters, and then the case study I have been saving for the end: the web edition of this book, built to follow its own advice, scored by both graders and by its own agent. It finishes with where I think this is going, marked as opinion.

## Keeping up with the standards

Every layer in this book rests on standards that move: Community Group reports, Internet-Drafts, dated MCP revisions, vendor proposals. Appendix B lists each one with its status and date, and explains how to read a status line. Write that status next to every standard you depend on, and check it again before you build on it.

## An agent-readiness roadmap for your team

After thirteen chapters of techniques, the honest question from a team is: in which order? Nobody does all of this in one sprint, and you should not try. Figure 14.1 is the roadmap I would propose to a team that starts from an ordinary, well-built website. It runs over four quarters and maps every step to the chapters that cover it and to what the two graders will show.

![Figure 14.1 — A four-quarter agent-readiness roadmap. Measurement starts in the first quarter and never stops. Access and perception come first, then content, then capabilities and trust. The bottom band shows what isitagentready.com and the Lighthouse Agentic Browsing category reflect at each stage.](images/figure-14-1.png)

**Quarter 1: measure, decide, fix the basics.** Run both graders on your key pages and write the scores down (Chapter 2). Classify a month of logs (Chapter 2, then Chapter 13), so you know who visits before you change anything. Decide your policy per kind of crawler and write it into robots.txt with Content Signals (Chapter 4). Fix the accessibility tree of your most important flows (Chapter 3). Start the content work too: structured data and Markdown versions of your key pages (Chapter 5). These steps are cheap, and they are what isitagentready.com's first three levels and the first Lighthouse audits (the accessibility tree, layout stability and llms.txt) check. Level 3 needs Markdown content negotiation, so it depends on your hosting.

**Quarter 2: finish the content, start on capabilities.** Complete the structured data, Markdown and llms.txt across the site, and begin the capability work: a documented API, an MCP server or WebMCP tools, designed as Chapter 7 describes. One discovery file (an MCP server card, an Agent Skills index or an API catalog) is what isitagentready.com's Level 4 asks for. If WebMCP is part of your plan, the Lighthouse WebMCP audits come into play in this quarter.

**Quarter 3: capabilities and trust.** Finish the capabilities, make them discoverable (Chapter 8) and add commerce if you sell (Chapter 11). This is the step that changes your product, so pick one channel first. In parallel, start on trust: authorization for agents acting on behalf of people (Chapter 11) and bot identity (Chapter 4). Level 5 of isitagentready.com checks some of exactly these: Web Bot Auth and authorization metadata.

**Quarter 4: trust, measurement and evolution.** Security and privacy (Chapters 10 and 11), the KPIs from Chapter 13, the evals and grader checks in CI from Chapter 12, and the habits that keep it all alive: a deprecation policy, a changelog, a watch list. From now on both graders run in CI, so nothing you built regresses unnoticed.

## Case study: the web edition of this book

A book that teaches agent-readiness should be agent-ready itself, so the web edition of this book is built to follow its own advice. It is a static site, generated from the same Markdown files as the printed book, which makes it a good test of how far a site without a server can go. Here is what it does and how it measured on 2 November 2026, before its first public deployment.[^ch14-1]

**What it publishes.** Semantic HTML with landmarks and a real search form. A Markdown version of every page at `<page>.md`, announced with `rel="alternate"` and a `Link` header. An llms.txt with one link per chapter, and the whole book as one Markdown file. A robots.txt that names AI crawlers by purpose and carries the Content Signal `search=yes, ai-input=yes, ai-train=no`. A sitemap with `lastmod`, an Atom feed of releases, schema.org `Book` and `Chapter` data, an Agent Skill that tells an agent how to read and cite the book (with a discovery index), and an ARD manifest. And three WebMCP tools: `search_book` (the search form, made into a declarative tool), `list_chapters` and `get_chapter`, both read-only.

**How it scored in Lighthouse.** With Lighthouse 13.6.0, the Agentic Browsing category, Chrome for Testing 156 and the WebMCP testing flag, against a local server that applies the production headers, six page types (home, chapter, part, about, release history and search results) all scored 1.00. The search results page first scored 0.95, because the results arrived after load and pushed the footer down (a layout shift of 0.164). Reserving the space fixed it. That small fix is a good example of why I like having a grader in CI: the problem was invisible to me and obvious to the audit.

**What isitagentready.com should see.** A live scan needs a deployed site, so on 2 November 2026 the book's checks were "expected" results against the local server: robots.txt, sitemap, Link headers, AI bot rules, Content Signals, Agent Skills and ARD all in place. One check is deliberately skipped: Markdown content negotiation. The site is hosted on Azure Static Web Apps, whose static routes cannot vary the response by the `Accept` header. Doing it would need a function or a proxy in front of every page, and I decided the `.md` URLs were enough. Because the levels are cumulative and Level 3 requires negotiation, I expect the site to stop at Level 2, "Bot-Aware", even though it passes Agent Skills and ARD, two checks from higher levels. I find that a useful lesson about levels, and I prefer to report it honestly than to add a proxy for a badge.

**What it taught me.** Three lessons from building it carry over to any site. The first is that generating everything from one source makes agent-readiness almost free to maintain. The llms.txt, the Markdown pages, the structured data and the WebMCP tools of the web edition all come from the same manuscript files and one settings file, so a new chapter shows up everywhere without anyone touching the agent files. The second is that hosting decides more than you expect. I could do everything a static host allows, and the one gap (negotiation by `Accept` header) comes from the platform, not from a lack of effort. When you choose hosting for a new site, add "can it vary a response by request header?" to the list of questions. The third is that the graders disagree, and that is fine. Lighthouse gives the site full marks and isitagentready.com will probably give it Level 2, because they measure different things: one looks at what a browser agent experiences on the page, the other at what a site publishes for agents in general. Reading both, check by check, told me much more than either score alone.

**What is left.** The WebMCP tools need the origin-trial token for real visitors (the testing flag is only for developers), the live scan needs the first deployment, and the Markdown negotiation stays a known gap. All three are in the book's own changelog, which is, of course, on the watch list.

## Where this is heading

I want to end the book with a few observations about direction. These are opinions, and I mark them as such.

The first is that platforms will do more of the work. Chapter 1 showed WebMCP and UCP spreading through e-commerce because Shopify turned them on, not because shop owners read the specs. I expect the same for structured data, Markdown versions, discovery files and probably bot verification: they become settings in your CMS, CDN or hosting, and the craft moves to choosing good defaults and checking that they work. That makes measurement and testing more important, not less.

The second is that identity becomes normal. Signed agent requests are still the exception in November 2026, but Cloudflare, AWS and Vercel already verify them, OpenAI signs its agent traffic and Google experiments with it. Once most serious agents sign, "who is this?" stops being guesswork, and the interesting questions move to "what may it do for whom?", which is Chapter 11's territory.

And the last one is less an opinion than a request. Most of the standards in this book are still open for comments: the WebMCP repository, the MCP SEPs, the IETF working groups. They are better when people who build real sites take part. If something in this book did not work for your site, that is useful information for the people writing these specs, and I hope you send it to them.

## Summary

- Every standard in this book moves on its own schedule. Watch the ones your site depends on, version what agents read from you, and re-check on a date you set rather than when something breaks.
- Plan the work over four quarters: measure and fix the basics, finish the content, add capabilities and trust, then measurement and evolution. Track the status of every standard you depend on in Appendix B.
- The book's own web edition scores 1.00 in Lighthouse's Agentic Browsing category and stops at isitagentready Level 2 on a static host, and that gap is a lesson rather than a failure.
- The standards are open for comments. If something in this book did not work for your site, that is useful information for the people writing them.

**What each role takes from this chapter**

| Role | What to do next |
| --- | --- |
| Architects | Keep the watch list and the four-quarter roadmap, and revisit both when a standard changes status. |
| Developers | Version what agents read from you, and keep a changelog with dates. |
| Product managers | Put the roadmap in the quarterly plan, with the checks that prove each step. |
| Content and SEO | Re-check the standards your content depends on (schema.org, llms.txt, Content Signals) on a date you set. |
| QA | Keep the graders in CI so nothing regresses while the standards move. |


[^ch14-1]: Measurements made for this book on 2 November 2026 and documented in the book repository's AGENT-READY.md.
