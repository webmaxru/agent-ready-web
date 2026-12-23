# Chapter 1: The agent-ready web: who visits now, and what the work is worth

This chapter covers

- Who and what visits a website in November 2026, from training crawlers to agents that book a stay for a person
- Chrome's two stages of the agentic web: agents searching the web and agents using it
- Agent-readiness as six layers: access, perception, content, capabilities, trust and operations
- The two public graders that define "agent-ready" today, the third check you run with your own agent, and how to use all three as instruments
- What the work is worth: which numbers it moves today, where the evidence stops, and when the right answer is to close the door
- A decision framework: what you want agents to do, which layer that needs and where to stop
- Nordlys Cabins, the running example, and a reading path for every role on a web team

Open the access logs of almost any public website and read them for ten minutes. Most of the lines are not people. Some are search engine crawlers that have visited for twenty years. Some are newer crawlers that collect text to train language models. Some are fetchers that grab one page because a person, somewhere, just asked an assistant a question about it. And a growing share look exactly like a person using Chrome, because they are a browser (driven by a model on the person's behalf) that reads the page, types into the form and presses the button.

Each of these visitors wants something different from your site. Each of them sees your site differently. And each of them can leave with the right answer, the wrong answer or no answer at all, depending on decisions your team made long before anyone said "agent" in a planning meeting.

This book is about those decisions. It answers one question: *how do I make my site work for AI agents?* In this first chapter we look at who visits a site today and how much, what "agent-ready" means when you take it apart, and how two very different tools from Cloudflare and Google turned that phrase into something you can measure, with a third check you run yourself. Then I introduce Nordlys Cabins, the small booking site we make agent-ready layer by layer through the rest of the book, give you a way to decide how far your own site should go, and show which chapters matter most for your role.

## A booking nobody watched

Let's start with a scene that is completely ordinary in late 2026. A person planning a winter trip opens their browser's assistant and types: "Find a cabin in Rondane for three people from the 2nd to the 5th of December, check it is free and book it for me." Then they go back to whatever they were doing — coffee, a meeting, the kids.

The assistant opens a search result for a small cabin-rental site. What happens next depends on how that site is built.

On one version of the site, the agent finds a page whose structure tells it everything. There is a heading with the cabin's name, a form labelled "Check availability" with fields called "Check-in", "Check-out" and "Guests", and a button that says what it does. The agent fills three fields, presses the button, reads "Fjellro is available from Wed, 2 Dec 2026 to Sat, 5 Dec 2026" from a status message and follows a link called "Book these dates". If the page also declares that form as a tool, the agent does not even need to find the fields: it calls `check_availability` with three values and gets the answer.

On the other version, which looks identical to a person with a mouse, the agent finds a page made of `<div>` elements. The date fields have no labels, only grey placeholder text. The date picker is a custom calendar that opens when you click a read-only box. The "Check" button is a styled `<div>` with a click handler. The content itself arrives half a second after the page loads, which moves everything down just as the agent is about to click. An agent that reads the page's structure finds almost nothing it can name. An agent that works from screenshots can probably get through it — slowly, with many model calls and some luck.

In Chapter 2 we build exactly this experiment and run it. A small script that finds controls only by their role and name (the way agents that read the accessibility tree do) completes all 13 steps of the booking on the first version and zero steps on the second. Nobody changed the business logic. Same server, same prices, same calendar. The only difference is how the front end was written.

Please note: in this scene nobody from the cabin company was watching. No sales person saw the failed booking, no analytics dashboard showed an abandoned form with a reason, no customer wrote an angry email. The agent tried, failed and moved on to a competitor whose site worked. That is the quiet part of the agentic web, and the reason I think every web team needs a plan for it.

## Who visits your site now

"AI agent" is used for many different things, and the differences matter for a site owner. Each kind of visitor identifies itself differently — or not at all — follows different rules and wants a different kind of content. So before we talk about readiness, let's sort the visitors. I find five groups useful, ordered from "reads your content in bulk" to "acts on your site for one person right now" (Figure 1.1).

![Figure 1.1 — Five kinds of automated visitor, ordered from reading in bulk to acting for one person. Training crawlers and search crawlers read many pages ahead of time. User-triggered fetchers read one page because a person asked. Browsing agents read and click in a real browser. Tool-calling agents skip the clicking and call declared tools or APIs.](images/figure-1-1.png)

### Training crawlers

Training crawlers download pages to build the datasets that language models learn from. OpenAI's GPTBot, Anthropic's ClaudeBot, Amazon's Amazonbot and Common Crawl's CCBot are well-documented examples. Some vendors also publish *control tokens* with no crawler of their own: Google-Extended tells Google whether content may be used for Gemini training and grounding (it does not affect Google Search), and Applebot-Extended does the same for Apple's models.[^ch01-1]

What these crawlers want is volume. They never book anything, and the value they give back to a site is indirect at best. They are also the biggest group by far. On Cloudflare's network, in the seven days to 2 November 2026, 41.4% of AI crawling was declared as training only and another 41.3% as training and search combined.[^ch01-2]

### Search and answer engines

The second group fetches pages so that an AI product can cite them in answers: OpenAI's OAI-SearchBot for ChatGPT search, Anthropic's Claude-SearchBot, PerplexityBot, and of course Googlebot, whose ordinary Search crawling also feeds AI Overviews and AI Mode.[^ch01-1] This group reads robots.txt like classic search crawlers. The difference is what happens to your content afterwards. A classic search result sends a person to your page. An AI answer may give the person what they needed without a click.

Cloudflare tracks this exchange as a *crawl-to-refer ratio*. In the week to 23 December 2026, Radar showed about 3,300 crawls per referral for Perplexity, 470 for Anthropic, 450 for OpenAI and 3.1 for Google.[^ch01-2] The numbers swing from week to week, and the order of the platforms moves with them: OpenAI and Anthropic are now level where OpenAI used to be nearly three times Anthropic. But the order of magnitude is clear: for most AI platforms, the crawling is far bigger than the traffic it brings.

### User-triggered fetchers

The third group is easy to miss in logs and very important for this book. When a person asks ChatGPT, Claude, Perplexity or Gemini about a specific page ("what are the cancellation terms on this cabin site?"), the assistant fetches that page right then, for that person. These fetchers have their own user agents: ChatGPT-User, Claude-User, Perplexity-User, and Google's family of user-triggered fetchers, which includes Google-Agent for "agents hosted on Google infrastructure to navigate the web and perform actions upon user request".[^ch01-3]

Here the vendors start to differ in a way every site owner should know. OpenAI writes about ChatGPT-User that "because these actions are initiated by a user, robots.txt rules may not apply."[^ch01-4] Perplexity says its user fetcher "generally ignores robots.txt rules",[^ch01-5] and Google says its user-triggered fetchers "generally ignore robots.txt rules" too.[^ch01-3] Anthropic is the documented exception: its help centre says all three of its bots, Claude-User included, honour robots.txt.[^ch01-6] In simple words, robots.txt is a reliable way to talk to the crawlers in the first two groups, and an unreliable way to talk to this one. Chapter 4 goes through the rules per vendor and shows how to identify these visitors properly.

### Browsing agents that read and click

The fourth group drives a real browser. ChatGPT's agent mode, Claude in Chrome, Gemini in Chrome's auto browse, Microsoft Edge's "Browse with Copilot", Perplexity Comet and Opera Neon are the consumer products. Developers build the same thing with Playwright MCP, Stagehand, browser-use and the computer-use APIs that OpenAI, Anthropic and Google offer.[^ch01-7]

These agents use your site the way a person does: they look at the page, decide what to do, then click, type or scroll, and look again. web.dev's guide to agent-friendly websites says agents view a site in three ways: screenshots, raw HTML and the accessibility tree, and that modern agents combine them.[^ch01-8] Chrome's agent-ready toolkit post calls the accessibility tree the agents' "primary data model".[^ch01-9]

Two practical consequences follow. First, most browsing agents arrive with an ordinary browser user agent, because they *are* an ordinary browser. You will not see "Claude in Chrome" in your logs. Second, how well they do on your site depends mostly on things web teams already know from accessibility work: real buttons and links, labelled form fields, stable layouts. Chapter 3 is about exactly that.

### Agents that call tools

The fifth group skips the clicking altogether. Instead of operating your user interface, the agent calls a function your site declares: an operation in a documented HTTP API, a tool on a Model Context Protocol (MCP) server, or a tool the page itself registers in the browser with WebMCP. The agent sends structured input ("check-in 2026-12-02, check-out 2026-12-05, 3 guests") and gets structured output back.

### What the traffic looks like

How big is all this? The best public numbers come from Cloudflare Radar, which sees a large share of the web's traffic. Table 1.1 collects the figures I use in this book, all for the seven days to 23 December 2026.[^ch01-2]

| Measure (Cloudflare Radar, 7 days to 23 Dec 2026) | Value |
|---|---|
| HTML requests by client type | non-AI bots 54.4%, humans 35.5%, AI bots 6%, mixed purpose 4.1% |
| AI crawling by declared purpose | training 42.9%, training and search 44.6%, search 11.5%, user action 0.6%, undeclared 0.3% |
| Content types served to AI bots | HTML 64.4%, images 8.1%, JavaScript 8.1%, JSON 7.3%, plain text 6.8%, Markdown 0.24% |
| Response status to AI bots | 200 for 74.1%, 403 for 7.9%, 404 for 3.5%, 301 for 5.5%, 429 for 1.7% |

The client-type split in the first row is the 2 November 2026 reading, kept as it was; the other three rows were re-read on 23 December 2026.

Only 0.6% of AI crawling is declared as "user action", the group that books cabins. That is small today, and it is the group with the highest value per request, because behind each request is a person with a task. The share fell from 3.7% in the November reading, which fits the same story: the crawlers grew, the user-triggered fetches did not. 7.9% of responses to AI bots are already 403 Forbidden, often decided at the CDN without the content team knowing. And Markdown, the format agents read most cheaply, is served in 0.24% of responses, although a Markdown version of a page is, at the median, 6.5% of the size of the HTML. We come back to all three in Chapters 4 and 5.

## Searching the web and using the web

The Chrome team offers a simple way to organise all of this. In its post "A developer toolkit to make your website agent-ready" (22 June 2026), it splits the agentic web into two stages: agents *searching* the web and agents *using* the web.[^ch01-9]

When agents search, they read. They find your pages, extract what they need and fold it into an answer or a plan. Training crawlers, search crawlers and user-triggered fetchers live mostly in this stage. The Chrome post says that for this stage "the principles for Search Engine Optimization (SEO) still apply", and Google's own Search documentation is very direct about what that means for Google. Its guide to optimising for generative AI features (last updated 10 July 2026) says Google Search does not use llms.txt files, Markdown versions of pages or special schema.org markup for its AI features, and that adding them "will neither harm nor help your site's visibility or rankings in Google Search".[^ch01-10]

When agents use the web, they act. They fill forms, compare options, add things to carts, book, cancel and sign in. Browsing agents and tool-calling agents live in this stage, and here classic SEO has little to say. A page can rank first for "cabin Rondane December" and still be impossible for an agent to book. Chrome's toolkit focuses on this second stage, and so does most of this book.

## What "agent-ready" means

Let's try a definition. A site is *agent-ready* when automated visitors can find it, are allowed in on terms the site chose, can perceive and read it accurately, can complete its key tasks reliably, and can be trusted, measured and kept working as the standards change.

That is a long sentence, and that is the point. "Agent-ready" is not one feature. It is a stack of properties, each one owned by different people on a web team, each one with its own standards and its own tools. Six layers fell out of the material naturally. They build on each other from the bottom up (Figure 1.2), and every chapter of the book belongs to one of them.

![Figure 1.2 — The six layers of agent-readiness and the chapters that build each one. Access decides who gets in. Perception makes the page understandable as structure. Content makes information cheap to read. Capabilities let agents act through declared interfaces. Trust covers identity, delegation, security and consent. Operations keeps it all measured, tested and current.](images/figure-1-2.png)

- *Access: who gets in.* The decision about which automated visitors may use your site and for what: robots.txt (an IETF standard since RFC 9309 in 2022), user-agent groups for each AI crawler, Content Signals, the IETF AI Preferences drafts and your CDN's controls. Access is a business decision before it is a technical one. Blocking the user-triggered fetcher that would have booked a cabin for a paying customer is usually a mistake, and it happens by accident more often than on purpose (Chapter 4).
- *Perception: can the agent understand the page.* The accessibility tree first, the DOM second and screenshots as the expensive fallback. This is the layer where agent-readiness and accessibility for people are almost the same work, which I consider the best news in this whole book (Chapters 2 and 3).
- *Content: can the agent read it cheaply and correctly.* Structured data, Markdown versions of pages, llms.txt, sitemaps and Link headers (Chapter 5).
- *Capabilities: can the agent act.* An HTTP API with an OpenAPI description, an MCP server, WebMCP tools in the page and discovery files that tell an agent what exists before it clicks. This is the largest layer and the one that changes fastest (Part 2, Chapters 6 to 9).
- *Trust: should anyone let the agent act.* Checking who a bot is, defending against prompt injection, and delegated, scoped and revocable access with consent and a human in the loop (Chapters 4, 10 and 11).
- *Operations: does it keep working.* Testing in CI, measuring agent traffic and outcomes, and evolving with standards that change every few months (Chapters 12 to 14).

Why layers and not a checklist? Because they explain *order* and *ownership*. You cannot usefully declare tools on a page whose forms are unreadable, and a beautiful MCP server does not help if your CDN answers the agent with 403. When a manager asks "are we agent-ready?", the honest answer is a short sentence per layer, not a yes or no.

## Three checks, three definitions

For most of the web's history, "is my site ready for X?" had a familiar answer: run the audit. Lighthouse for performance, axe for accessibility, the Rich Results Test for structured data. In 2026 agent-readiness got its audits too. Two of them matter more than all the others, because they come from the companies that run much of the infrastructure agents travel through: Cloudflare and Google. They are free, they are well documented, and they measure very different things. Neither of them ever tries to book a cabin, though, which is why this book adds a third check that you run yourself: your own agent, given a task your business cares about.

### isitagentready.com

Cloudflare launched isitagentready.com on 17 April 2026, during its Agents Week, with the blog post "Introducing the Agent Readiness score. Is your site agent-ready?"[^ch01-11] You give it a URL. Cloudflare's servers fetch a set of well-known paths and headers from your site, query DNS, and load the page in a headless browser to look for WebMCP tools. The result is a status per check (pass, fail, neutral or unable to check), evidence for each one, and a *level* from 0 to 5.

As of December 2026 the scanner documents 24 checks in five categories:[^ch01-12]

- *Discoverability*: robots.txt, a sitemap, Link response headers and DNS records for AI discovery (DNS-AID).
- *Content accessibility*: Markdown content negotiation.
- *Bot access control*: AI bot rules and Content Signals in robots.txt, and a Web Bot Auth key directory (informational).
- *Discovery*: MCP Server Card, A2A Agent Card, Agent Skills index, WebMCP tools, API catalog, OAuth discovery and Protected Resource Metadata, Auth.md, an Agentic Resource Discovery (ARD) manifest and the Personal Agent Protocol (informational).
- *Commerce*: x402, MPP, UCP, ACP and AP2, scored only when the scanner detects that the site sells something.

The levels are a ladder (Table 1.2). Each level requires the one below it.

| Level | Name | Requirement (as documented on 2 Nov 2026) |
|---|---|---|
| 0 | Not Ready | does not meet Level 1 |
| 1 | Basic Web Presence | 2 of 3: robots.txt, sitemap, Link headers |
| 2 | Bot-Aware | Level 1, plus both AI bot rules and Content Signals in robots.txt |
| 3 | Agent-Readable | Level 2, plus Markdown content negotiation |
| 4 | Agent-Integrated | Level 3, plus 1 of 4: MCP Server Card, A2A Agent Card, Agent Skills, API Catalog |
| 5 | Agent-Native | Level 4, plus 2 of 3: Web Bot Auth, all four integration checks, auth metadata |

### Lighthouse Agentic Browsing

Google added an "Agentic Browsing" category to Lighthouse in version 13.2.0 (1 May 2026) and put it in the default configuration in 13.3.0 a week later.[^ch01-13] It needs Chrome 150 or later. In Lighthouse 13.9.1, the current release in December 2026, the category has seven audits:[^ch01-14]

- `agent-accessibility-tree`: the accessibility tree is well formed. It fails if any of 33 axe-core rules fails (button and link names, form labels, valid ARIA and similar).
- `webmcp-form-coverage`: lists forms that do not declare a WebMCP tool.
- `webmcp-registered-tools`: lists the WebMCP tools the page registers and warns above 40.
- `webmcp-schema-validity`: checks that declared tools have valid names, descriptions and parameters.
- `cumulative-layout-shift`: the familiar Core Web Vitals metric, because layout shifts make agents click the wrong thing.
- `llms-txt`: if the site has an llms.txt, it should have a heading, at least one link and some content.
- `ard-schema`: if the site publishes an ARD manifest, it should be valid.

The category does not produce a 0 to 100 score. The report shows a fraction of passed audits, and Chrome's documentation calls it "informational and unbenchmarked". The WebMCP audits only see tools when Chrome runs with the WebMCP origin trial or its testing flag. And the category's own description in the Lighthouse source says it is "still under development and subject to change".

### Your own agent

The two public graders share a blind spot that matters: neither of them ever tries to do anything on your site. isitagentready.com reads files and headers. Lighthouse loads one page and inspects its structure. A site can pass both and still lose the booking, because the form asks for a date in a format no agent can fill, or because the confirmation arrives after the agent has given up.

So the third check is the one only you can run: give a real agent a task your business cares about, and watch what happens. There are three ways to do it, and they cost very different amounts.

**A scripted walk.** A small Playwright script that finds controls only by their role and accessible name, the way agents that read the accessibility tree do, and follows the task step by step. It is deterministic, free and fast, and it fails for the reasons a structure-reading agent fails. In Chapter 2 it completes all 13 steps of a booking on the semantic page and none on the `<div>` page. Use it as a regression test, which is what Chapter 12 does.

**A real browsing agent.** Give ChatGPT's agent mode, Claude in Chrome or Gemini in Chrome the task in plain words, against a public copy of your site, and count the steps, the time, the retries and the cost. This is the closest thing to the visitor in the scene that opens this chapter. It is also noisy: the answer changes with every model release, so read it as a rate, never as a pass or a fail.

**Your own client.** If your site publishes an API, an MCP server or WebMCP tools, connect a client of your own and call the tools the way an agent would. That is where tool design shows up: a description that misleads, a schema that rejects a sensible value, an error that gives the model nothing to correct (Chapter 7).

Whichever you use, record the same four things with every run: the task, the model or browser, the specification revision and the outcome. A result without them cannot be compared with anything, which is how agent evaluation turns into folklore.

The third check tells you what the graders cannot: whether the job gets done, and what the agent does on the way. In Chapter 12 an injection eval with real models shows a model cancelling a guest's booking because a review told it to, and no file check would ever have found that. What it does not give you is a number you can gate a build on. That is the split this book keeps: deterministic checks gate a merge, agent checks report a rate.

### Why they disagree

Put the two graders side by side and they hardly overlap (Figure 1.3). isitagentready looks at the server and never reads your accessibility tree. Lighthouse looks at one page and never checks your robots.txt for AI rules or your MCP server card. Only two things appear in both: WebMCP (which isitagentready detects but does not count towards the level) and ARD (which they look for at different paths).

![Figure 1.3 — What the two graders check, mapped onto the six layers. isitagentready.com reads files and headers the server publishes (access, content formats, discovery, commerce). Lighthouse Agentic Browsing loads one page and checks perception, stability and in-page tools. WebMCP and ARD are the only overlaps.](images/figure-1-3.png)

When the research for this book re-scanned the same 44 well-known sites with isitagentready on 23 December 2026 (one refused the scanner that day), nobody sat at Level 2, 3 or 5. Sites were either at Level 0 or 1 (35 of them) or at Level 4 (8).[^ch01-15] The Level 4 group was Cloudflare's own properties, isitagentready.com itself, docs.stripe.com, supabase.com, netlify.com and modelcontextprotocol.io. vercel.com serves Markdown negotiation, an API catalog, an Agent Skills index, an ARD manifest and four WebMCP tools, and it is still at Level 1, because its sitemap is missing. The scanner finds those four tools; Lighthouse's Agentic Browsing category, run against the same page on the same day, finds none of them. That gap is why this book uses both instruments.

Why do they disagree? They ask different questions: "has this site published the things agents look for?" against "can an agent make sense of this page?" They encode opinions: isitagentready makes Content Signals (a robots.txt extension that Cloudflare authored, published as an individual IETF draft) a hard gate for Level 2, while WebMCP does not count at all. Lighthouse checks the 33 accessibility rules that agents need and leaves out the ones they do not (colour contrast, for example), which makes it a floor for agents and not an accessibility audit for people. And they move.

Lighthouse changed the category in every minor release since May 2026. Version 13.6.0 (27 October 2026) moved the ARD manifest to `/.well-known/ard.json` and warned that `/.well-known/ai-catalog.json` was a legacy location, while isitagentready's fix prompt still told sites to publish `ai-catalog.json`. By 13.9.1 (19 December 2026) that warning was gone: the audit now complains only when the two locations serve different manifests, which is the same thing the scanner wants. The two graders converge and diverge again with every release, which is the point of this section.

> **Warning:** Do not put "reach Level 4" or "pass all agentic audits" in your roadmap as a goal in itself. Use the checks as instruments. Report per-check changes, decide which checks are irrelevant for your site (commerce protocols on a documentation site, for example) and say so explicitly, so nobody chases points.

### How this book uses the three checks

This book uses the two public graders as complementary instruments, with your own agent as the third check. Every chapter that adds a layer ends with a section called "What the checks say": both public graders re-run on Nordlys (for a site on `localhost`, a local re-implementation of isitagentready's documented checks that we write in Chapter 2), the check ids that moved are named, and where it is cheap your own agent walks the task again. Chapter 12 turns the deterministic part into CI and the agent part into an eval that reports a rate.

The habit I want you to take from this book is the one in Chapter 2: measure, change one layer, measure again. A score you cannot explain is useless. A per-check change you caused is information.

## Where the web is in November 2026

How many sites have done any of this? Again Radar has the best public answer. Since April 2026 its "Adoption of AI agent standards" widget reports, every week, how many of the top 200,000 domains pass each isitagentready check. The snapshot of 21 December 2026 covers 113,857 domains that were scanned successfully (Table 1.3).[^ch01-16]

| Check (Radar, 113,857 domains, 21 Dec 2026) | Domains passing | Share |
|---|---|---|
| robots.txt | 98,626 | 86.6% |
| AI rules in robots.txt (wildcards count) | 96,109 | 84.4% |
| Sitemap | 82,339 | 72.3% |
| Content Signals | 11,507 | 10.1% |
| Universal Commerce Protocol (UCP) | 5,599 | 4.9% |
| Markdown negotiation | 6,036 | 5.3% |
| WebMCP | 6,054 | 5.3% |
| API catalog | 1,456 | 1.28% |
| MCP Server Card | 1,403 | 1.23% |
| Agent Skills | 823 | 0.72% |
| Web Bot Auth | 165 | 0.15% |

The basics are everywhere, the agent-specific parts are rare, and there is a cliff right after the files most sites published years ago for search engines. Cloudflare's first measurement in April 2026 found Content Signals on 4% of sites and MCP Server Cards together with API catalogs on fewer than 15 sites in the whole dataset, measured a little differently.[^ch01-11] Small numbers, moving fast. That is exactly the moment when the cost of getting ahead is low.

### Platforms move the needle

Look at UCP and WebMCP in that table. The Universal Commerce Protocol is on 4.9% of the top domains and WebMCP on 5.3%, far more than most of the discovery files, and both jumped in six weeks: WebMCP from 1.42%. The same is true of two checks nobody would expect to grow on their own, DNS-AID (0.72% to 6.1%) and the Personal Agent Protocol file (0.02% to 4.3%). Jumps of that shape are platforms shipping a check, not authors adopting one. Did thousands of shop owners read the specs over the summer? Of course not. Their platform did it for them. When the book's research scanned Shopify storefronts (allbirds.com, brooklinen.com and kith.com) on 2 November 2026, each one shipped a WebMCP adapter with 12 tools such as `search_catalog`, `add_to_cart` and `proceed_to_checkout`, a UCP profile at `/.well-known/ucp` and OAuth metadata, all by default.[^ch01-15] Ilya Grigorik of Shopify put it plainly in the W3C discussion about a future Agentic Web Working Group: "Shopify deploys WebMCP across millions of storefronts."[^ch01-17]

That gives us the first practical rule of this book: *check what your platform already does before you build anything*. If your shop runs on a platform that publishes UCP and WebMCP tools, your job is to know what they say about you, test them and fill the gaps, not to write your own. If your CDN can add Content Signals or serve Markdown, the decision is about policy, and the implementation is a toggle. Chapter 6 turns this into a check per platform.

### Why now

Every few years the web gets a new kind of client that sites have to learn to serve: search crawlers, mobile browsers, installable web apps. Agents are that new client now. The measurement exists, the standards are young but real, and the platforms are committing. UCP published a draft for lodging bookings on 25 September 2026, co-developed by companies such as Amadeus, Booking.com, Expedia Group, Google, Hilton, Marriott and Trip.com.[^ch01-18] For a booking site like the one in this book, that is a signal hard to ignore.

## What the work is worth, and when to close the door

Every agent-readiness plan meets the same question in its first budget conversation: what does this buy us? I would rather answer that with the numbers this book can support and the places where the evidence stops than repeat the marketing around the topic.

**What the work moves today.** Four measures have real evidence behind them in November 2026.

*Whether agents can complete the key task.* This is the strongest and least glamorous measure. The same booking takes 13 of 13 steps on a semantic page and zero on a `<div>` page, as the experiment in Chapter 2 shows. A booking that fails this way is not a lost conversion in a dashboard; nobody sees it at all, and the agent moves on to a competitor.

*The cost of an answer.* A Markdown version of a page is at the median 7.9% of the size of its HTML, and on Nordlys the Markdown pages saved 53% to 81% of the tokens of the HTML page (Chapter 5). When Cloudflare reworked its own developer documentation for agents, an agent answering technical questions from it "consumed 31% fewer tokens and arrived at the correct answer 66% faster than the average site that is not refined for agents."[^ch01-11] Fewer tokens per answer is a cost the agent's owner pays, and a reason for that agent to prefer your site over the one next door.

*What comes back.* Crawl-to-refer ratios put the trade in plain numbers: in the week to 23 December 2026, about 3,300 crawls per referral for Perplexity, 470 for Anthropic, 450 for OpenAI and 3.1 for Google.[^ch01-2] For most AI platforms the crawling dwarfs the traffic that returns; for Google the ratio sits in the range of ordinary search behaviour. That is why allowing a training crawler and allowing Google's AI surfaces are different business decisions, even though both are "AI".

*What you spend on the wrong visitors.* Sixteen percent of responses to AI bots are already 403, often decided at a CDN without the content team knowing, and Markdown, the format agents read most cheaply, is served in under 0.1% of responses.[^ch01-2] A site that refuses everyone, or serves everyone HTML, pays for both mistakes: it loses the visitors who would have completed a task, and it keeps paying for traffic that will never convert.

**Where the evidence stops.** There is no public, independent study in November 2026 that shows how many bookings or sales agent-readiness brings compared with sites that are not agent-ready, and I will not pretend otherwise. Referrals also measure only the part of the agentic web that still ends with a person on your page: an agent that books through your API or MCP server never loads a page and never sends a referral. So the honest business case today is: agents can complete our key tasks, cheaply and reliably, and we can see them do it. Revenue attribution comes later, and Chapter 13 shows how to start collecting the data for it.

**When to close the door.** Agent-readiness is not the same as openness, and part of the business case is deciding what not to give away. Training crawlers return nothing to a site: no referral, no booking, and the platforms that train hardest are the ones whose crawl-to-refer numbers look worst. Pay per crawl over HTTP 402, licensing your text for training with TDMRep, and a robots.txt policy that separates purposes are all legitimate answers; Appendix C covers the first two in detail. The decision is per kind of visitor and per purpose, taken from your own logs rather than from a default (Chapter 4), and rate limits that explain themselves belong to the same policy.

Here is the short version I use with teams. Pick the task with the most revenue behind it and write down what an agent would have to do to complete it. If the answer needs nothing you have, you are done. If it needs one layer, add that layer. If it needs all six, add them in the order of the roadmap in Chapter 14, and measure after each one.

## Meet Nordlys Cabins

A book about making sites agent-ready needs a site. Ours is *Nordlys Cabins* (nordlys.example), a small, fictional company that rents six cabins in Norway, from Fjellro in Rondane, a timber mountain cabin for six with a fireplace and ski-in access, to Reine Rorbu, a fisherman's cabin for two in Lofoten. "Nordlys" is Norwegian for the northern lights. Living in Oslo, I could not resist :)

I chose a booking site on purpose, and the more research went into this book, the better the choice looked. A booking site has everything the book needs: public content that agents read (cabins, a travel guide, an FAQ), a search with filters, an availability check with dates, a booking form with personal data, a confirmation with a reference number, member accounts with "my bookings", a cancellation flow with money attached, and reviews written by other people. It is small enough to understand completely, and real enough that every layer has something to change. And, as we saw above, the lodging industry now has its own draft commerce standard.

The site is a small Node.js application (Hono on Node 24, with data in memory) in the book's public demos repository, webmaxru/agent-ready-web-demos, folder `nordlys-cabins/`. Two things about it matter before Chapter 2.

### Two front ends

Nordlys Cabins has two front ends over the same business logic. The *clean* front end is what I would write today: semantic HTML, labelled native controls, real links and buttons, server-rendered content. The *legacy* front end is what many real booking sites still ship, built on purpose to be hostile to agents and assistive technology: clickable `<div>` elements, a custom date picker behind a read-only input, placeholder-only fields and content that JavaScript injects late. Chapter 3 takes it apart.

### One layer per chapter

The second thing is the layer system. Every chapter that changes the site adds one folder, `nordlys-cabins/layers/NN-slug/`, which plugs robots.txt files, headers, head tags, page scripts, routes and middleware into the app through a small set of hooks, without touching the shared application code. You start the site "as it is after Chapter N" with one flag. So you can always compare before and after, and so can the graders.

> **Hands-on:** If you want to run the site now, you need Node.js 24 or later and Git. The commands below start the clean site with every layer, then the legacy baseline that Chapter 2 begins with. If you do not run code, skip to "Deciding how far to go". Nothing later in this chapter depends on it.

```sh
git clone https://github.com/webmaxru/agent-ready-web-demos.git
cd agent-ready-web-demos
npm install
npm start                                   # clean front end, every layer, http://127.0.0.1:3000
npm start -- --upto=6                       # the site as it is after Chapter 6
npm run start:baseline -w nordlys-cabins    # legacy front end, no layers: the Chapter 2 baseline
```

Layer folders are numbered by chapter, so `--upto=6` means "every layer of Chapters 1 to 6". Chapter 6 adds no layer of its own, so this is the site at the end of Chapter 5. The table in "About this book" lists each chapter's layer folders.

## Deciding how far to go

Six layers and a long list of checks can look like a to-do list with no end. It is not, because no site needs all of it. The question that sorts the work is: *what do you want agents to do on your site?* Each of five answers adds layers to the previous one.

- *Read your content.* An answer engine quotes your cancellation policy correctly. That needs access, perception and content (Chapters 3 to 5).
- *Find you and what you offer.* An agent learns which cabins exist before it clicks. That adds structured data and discovery files (Chapters 5 and 8).
- *Act as a guest.* An agent checks availability and starts a booking without an account. That adds a page an agent can operate, and declared tools where they pay off (Part 2).
- *Act for a member.* An agent lists or cancels "my bookings" for a signed-in person. That adds delegated access, consent and confirmations (Chapter 11).
- *Pay.* An agent completes a purchase. That adds an agent-safe checkout and, where it fits, a commerce protocol (Chapter 11).

Chapter 6 rates every interface against the same five properties and walks a decision tree for four kinds of site. Here I only want to give you the order. Table 1.4 is the plan I recommend, in five stages. The level rules are from the scanner's own documentation, and the Lighthouse audit ids are from Lighthouse 13.6.0.[^ch01-19][^ch01-20]

Table 1.4 A staged adoption plan mapped to the graders (as of November 2026)

| Stage | Work | Chapters | isitagentready.com | Lighthouse Agentic Browsing |
|---|---|---|---|---|
| 1. Be readable and reachable | Semantic HTML, labels, a clean accessibility tree, robots.txt, sitemap, Link headers | 2, 3, 4, 5 | Level 1 | `agent-accessibility-tree`, `cumulative-layout-shift` |
| 2. Say what agents may do | AI user-agent rules and Content Signals in robots.txt, structured data | 4, 5 | Level 2 | none |
| 3. Serve content cheaply | Markdown through content negotiation, llms.txt | 5 | Level 3 | `llms-txt` |
| 4. Offer actions | API and API catalog, MCP server and server card, WebMCP tools, tool design, discovery files | 6 to 9 | Level 4 | `webmcp-registered-tools`, `webmcp-form-coverage`, `webmcp-schema-validity`, `ard-schema` |
| 5. Know who acts, and for whom | OAuth metadata and delegated access, bot verification, commerce where it fits | 4, 11 | Level 5 | none |

Two comments, because the graders are tools with opinions. WebMCP does not change the level: isitagentready.com detects it, but it is not part of any level rule, and Lighthouse is the grader that sees it. And Level 2 is one vendor's vocabulary. The IETF working group on AI preferences has drafts of its own,[^ch01-21] so don't let anyone believe that Level 1 means "not agent-ready" when the actual gap is one line in robots.txt.

Where to stop is part of the plan. Level 5 asks for two of three: Web Bot Auth, all four integration files, or auth metadata. For Web Bot Auth the scanner looks for your own signatures directory, which only makes sense if your site sends bot traffic, and "all four" includes an A2A Agent Card. Nordlys verifies bots instead of signing (Chapter 4) and runs no agent of its own. By the published criteria, Nordlys after Chapter 11 is at Level 4 with one of the three Level 5 ingredients, its OAuth metadata. Reaching Level 5 would mean publishing files that describe nothing real. I'd rather explain to a manager why we stopped at Level 4 :)

## Reading paths for every role

Agent-readiness is a whole-team job. Every chapter starts with plain-language sections, and sections with code begin with a "Hands-on" note that tells you what the code achieves and where to pick up again if you skip it. Table 1.5 is my suggestion for a first read per role. Appendix A turns it into a checklist per role.

Table 1.5 Reading paths per role

| Role | Read first | Then |
|---|---|---|
| Front-end developer | 2, 3, 9 | 5, 6, 7, 10, 12 |
| Full-stack or back-end developer | 2, 7, 8 | 4, 6, 9, 10, 11, 12 |
| Designer (UX, UI, design system) | 2, 3 | 6, 7, 11 |
| Content, SEO or marketing | 1, 4, 5 | 8, 12 |
| Product manager | 1, 2, 6 | 4, 11, 12 |
| Architect or tech lead | 1, 6, 8 | 4, 10, 11, 12 |
| QA and test engineer | 2, 3, 12 | 6, 7, 10 |
| Security engineer | 4, 10, 11 | 8, 9 |
| Analytics and growth | 1, 12 | 4, 5, 6 |

## What this book is and is not

The book is vendor-agnostic, written from the site owner's point of view, and honest about evidence: every number comes with its source and date, every standard with its status. It is not a WebMCP book. WebMCP is one layer here, and my previous book, "Tools, Not Clicks: Building Agent-Ready Websites with WebMCP", covers it in depth, with a free web edition at https://webmcp.salnikov.no. And it is not legal advice. Chapters 4, 10 and 11 touch copyright reservations, data protection and the EU AI Act with dates and sources, and point you to the people who should make those calls.

## Summary

- Automated visitors fall into five groups: training crawlers, search and answer crawlers, user-triggered fetchers, browsing agents that read and click, and agents that call tools. The last three act for one person right now, and several vendors say robots.txt may not apply to user-triggered fetchers.
- Cloudflare Radar (seven days to 23 December 2026) shows AI bots at 6% of HTML requests plus 4.1% mixed purpose, Markdown in 0.24% of responses to AI bots and 7.9% of those responses refused with 403.
- Chrome splits the agentic web into agents searching it, where SEO principles still apply, and agents using it, where the structure of your pages and interfaces decides whether a task succeeds.
- Agent-readiness is a stack of six layers: access, perception, content, capabilities, trust and operations, each with its own standards, tools and owners.
- isitagentready.com checks what your server publishes (24 checks, Levels 0 to 5). Lighthouse's Agentic Browsing category checks the page as an agent perceives it (seven audits). They barely overlap and change often. Neither ever completes a task, so the third check is your own agent doing one. Use all three as instruments and report per-check changes.
- The business case today is about completed tasks, the cost of an answer and what comes back, not revenue attribution: no independent study yet ties agent-readiness to bookings, and an agent that books through an API never sends a referral. Restricting training crawlers is part of the same decision, not a failure of readiness.
- Adoption is low but the platform-shaped checks move fast: Content Signals on 10.1% of the top domains, Markdown negotiation on 5.3%, WebMCP on 5.3%, up from 1.42% in November (Radar, 21 December 2026). Platforms move these numbers far more than individual sites, so check what your platform already does first.
- Decide what you want agents to do (read, find, act as a guest, act for a member, pay), add the layers that needs in stages, and write your target as checks. Nordlys stops at Level 4 on purpose.

**What each role takes from this chapter**

| Role | What to do next |
| --- | --- |
| Product managers | Decide what agents may do on your site (read, find, act for a guest, act for a member, pay), and what each of those is worth. Write the target as checks, not as a level. |
| Architects | Map the six layers to the people who own them, and agree the order of work before anyone builds. |
| Developers | Run all three checks on one key page this week: both public graders and your own agent on the task that matters. |
| Content and SEO | Bring the access logs and the crawler questions to the policy meeting; Chapter 4 is where they become a decision. |
| Designers | Note which flows an agent will have to operate, because their structure is designed in Chapter 3. |
| Analytics | Find out today what share of your traffic is automated, and how much of it you cannot name. |


[^ch01-1]: Vendor documentation of AI crawlers: OpenAI, "Overview of OpenAI Crawlers", https://platform.openai.com/docs/bots, Google, "Google's common crawlers", https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers, Apple, "About Applebot", https://support.apple.com/en-us/119829, Amazon, "Amazon Web Search crawlers", https://developer.amazon.com/amazonbot, and Common Crawl, "CCBot", https://commoncrawl.org/ccbot (all retrieved November 2026).
[^ch01-2]: Cloudflare Radar, "AI Insights", https://radar.cloudflare.com/ai-insights, traffic widgets for the seven days from 26 October to 2 November 2026 (retrieved November 2026).
[^ch01-3]: Google for Developers, "Google User-Triggered Fetchers", https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers (retrieved November 2026).
[^ch01-4]: OpenAI, "Overview of OpenAI Crawlers", https://platform.openai.com/docs/bots (retrieved November 2026).
[^ch01-5]: Perplexity, "Perplexity Crawlers", https://docs.perplexity.ai/guides/bots (retrieved November 2026).
[^ch01-6]: Claude Help Center, "Does Anthropic crawl data from the web, and how can site owners block the crawler?", https://support.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (retrieved November 2026).
[^ch01-7]: Product documentation: Claude Help Center, "Get started with Claude in Chrome", https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome, Google, "The new era of browsing: Putting Gemini to work in Chrome", https://blog.google/products-and-platforms/products/chrome/gemini-3-auto-browse/, Microsoft Support, "Browse with Copilot", https://support.microsoft.com/en-us/edge/copilot/browse-with-copilot, and Microsoft, "Playwright MCP server", https://github.com/microsoft/playwright-mcp (all retrieved November 2026).
[^ch01-8]: web.dev, "Build agent-friendly websites", https://web.dev/articles/ai-agent-site-ux (retrieved November 2026).
[^ch01-9]: Chrome for Developers, "A developer toolkit to make your website agent-ready", 22 June 2026, https://developer.chrome.com/blog/agent-ready-toolkit (retrieved November 2026).
[^ch01-10]: Google Search Central, "Google's Guide to Optimizing for Generative AI Features on Google Search", https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (retrieved November 2026).
[^ch01-11]: Cloudflare blog, "Introducing the Agent Readiness score. Is your site agent-ready?", 17 April 2026, https://blog.cloudflare.com/agent-readiness/ (retrieved November 2026).
[^ch01-12]: isitagentready.com, "Is Your Site Agent-Ready? Full Documentation", https://isitagentready.com/llms-full.txt (retrieved November 2026).
[^ch01-13]: GoogleChrome/lighthouse on GitHub, release notes for v13.2.0, v13.3.0, v13.6.0 and v13.9.1, https://github.com/GoogleChrome/lighthouse/releases (retrieved 23 December 2026).
[^ch01-14]: Chrome for Developers, "Lighthouse agentic browsing scoring", https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring, and the Lighthouse 13.9.1 source, core/config/agentic-browsing-config.js, https://github.com/GoogleChrome/lighthouse (retrieved 23 December 2026).
[^ch01-15]: Scans made for this book on 2 November 2026: 49 sites submitted to https://isitagentready.com/api/scan (44 answered), and Lighthouse 13.6.0 runs of the Agentic Browsing category in Chromium 156 with the WebMCP testing flag. Re-run on 23 December 2026: the same 44 sites submitted to the same API (43 answered, amazon.com refused with 503) and Lighthouse 13.9.1 runs in Chrome 159.0.8154.58.
[^ch01-16]: Cloudflare Radar, "AI Insights: Adoption of AI agent standards", https://radar.cloudflare.com/ai-insights#adoption-of-ai-agent-standards, snapshot of 2 November 2026, including the Ecommerce domain category (retrieved November 2026).
[^ch01-17]: Comment by Ilya Grigorik on the W3C Agentic Web Working Group charter discussion, https://github.com/w3c/strategy/issues/576 (retrieved November 2026).
[^ch01-18]: Universal Commerce Protocol, https://ucp.dev/, Lodging section and co-developer list (retrieved November 2026).
[^ch01-19]: isitagentready.com documentation for agents, https://isitagentready.com/llms-full.txt (retrieved November 2026). The level rules are quoted verbatim.
[^ch01-20]: "Lighthouse agentic browsing scoring", Chrome for Developers, https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring, and the category configuration in Lighthouse 13.9.1, https://github.com/GoogleChrome/lighthouse/blob/main/core/config/agentic-browsing-config.js (retrieved 23 December 2026).
[^ch01-21]: "Vocabulary For Expressing Content Signals", Internet-Draft draft-romm-aipref-contentsignals-00, IETF Datatracker, https://datatracker.ietf.org/doc/draft-romm-aipref-contentsignals/ (retrieved November 2026). The IETF AIPREF working group's own drafts are draft-ietf-aipref-vocab and draft-ietf-aipref-attach (Chapter 4).

