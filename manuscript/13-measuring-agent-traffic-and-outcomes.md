# Chapter 13: Measuring agent traffic and outcomes: who visits, what they get, what comes of it

This chapter covers

- The three questions every useful agent metric answers, and why most dashboards stop at the first
- An evidence ladder for identifying agents, with an honest unknown bucket
- A log classifier that runs on any server, and the policy checked against the log
- Tool calls counted beside page views, and referrals and crawl-to-refer ratios read with their limits
- Three or four KPIs per team, and bookings attributed to the kind of visitor that made them

Chapter 12 kept the site from drifting. This chapter asks what agents actually do on it once it is live. Chapter 2 gave a first look at your own access logs; here we build the classifier properly, add an analytics layer to Nordlys Cabins and turn the numbers into decisions a team can act on.

The order matters. Most teams start with a chart of AI traffic and stop there, because the chart is easy and the question behind it is not. So we start from the three questions a business actually asks, work down to the log lines that can answer them, and stay honest about the part of the agentic web that never appears in a log at all.

At the end, Nordlys logs every request with the class of visitor that made it, attributes bookings to that class, and serves a dashboard at `/__agents`. The classifier itself is in `chapters/13-measuring-agent-traffic/` of the demos repository, with no dependencies, so it runs on any server.

## Three questions worth measuring

Before we open any log file, let's agree on what we want to learn — otherwise every chart looks interesting and none of them changes a decision. I find that every useful agent metric answers one of three questions.

**Who visits?** How many requests come from training crawlers, search crawlers, fetchers acting for one person, browsing agents and the rest, and how that changes over time. This is the question most dashboards stop at.

**What do they get?** The status codes and content types that each group receives. A site that answers 403 to every AI crawler and a site that answers 200 with clean Markdown both have "AI traffic", but they made very different decisions. Chapter 4 was about making those decisions on purpose. This is where you check that the server does what the policy says.

**What comes of it?** The outcomes: people who arrive from an answer in ChatGPT or Perplexity, bookings that an agent completes, tool calls that succeed. Outcomes are what a business cares about, and they are the hardest to measure, because the agent-driven part of the funnel often happens far away from your pages.

## Finding agents in your logs

A request tells you a few things about itself: a user agent string, a source IP address, sometimes a `Referer`, and (more and more often) a signature. Each of these is evidence of a different strength. Let's go through them from the weakest to the strongest, because the order is the whole point.

Now the uncomfortable part. Many agents that act for people run inside an ordinary browser. Claude in Chrome, Gemini in Chrome and Copilot in Edge work in the person's own browser,[^ch13-1] so (as far as their documentation shows) their requests carry that person's user agent, cookies and IP address. Cloud browsers that do not sign look like any other Chrome. No log analysis can reliably separate those visits from people, and I would be careful with any product that claims it can from the user agent and IP alone.

So the `unknown` bucket in our classifier is honestly named. It holds mostly people, plus some agents that do not identify themselves. What you *can* measure for that bucket is how it behaves on the agent-facing parts of your site: calls to WebMCP tools (Chapter 9 can count them in the page), visits to `.md` URLs or requests with `Accept: text/markdown`, hits on llms.txt. A person rarely reads your llms.txt.

Figure 13.1 puts the evidence in order.

![Figure 13.1 — The evidence ladder. From the strongest evidence (a verified Web Bot Auth signature) to none at all, with what each kind of evidence proves and the label the Nordlys classifier gives the request.](images/figure-13-1.png)

The classifier we build next follows this ladder from the top. It takes the strongest evidence a request carries, and it records which evidence that was, so that every number in a report can say how sure it is.

## Hands-on: a log classifier for any server

> **Hands-on:** This section builds a command-line tool that reads an access log and prints a report like Listing 13.2. If you do not write code, skip to Listing 13.2 to see what the report contains, then continue with "Referrals: what comes back".

The tool lives in the demos repository under `chapters/13-measuring-agent-traffic/`. It has no dependencies, so it runs anywhere Node.js runs, against the logs of any server (nginx, Apache, a CDN export or the JSON log of a Node app). It has four parts: a rules file, a parser, the classifier and the report.

### The classifier: the ladder in code

Listing 13.1 is the heart of the tool. Read the four numbered comments and you have the evidence ladder from Figure 13.1.

**Listing 13.1** `chapters/13-measuring-agent-traffic/lib/classify.mjs` (excerpt) — the classify function

```js
/**
 * Returns { class, agent, operator, platform, evidence }.
 *   class:    signed-agent | training | search | user-fetch | browsing-agent | other-bot | unknown
 *   evidence: signature | ip-range | ua-only (no range file to check) | spoofed (UA claims an
 *             agent, the IP is outside its published ranges) | invalid-signature | none
 */
export function classify(req, rules) {
  const ua = req.userAgent ?? '';
  const claimed = rules.agents.find((a) => ua.toLowerCase().includes(a.token.toLowerCase()));

  // 1. A verified Web Bot Auth signature beats everything a request says about itself.
  if (req.signature === 'verified' && req.signatureAgent) {
    const platform = rules.signatureAgents[req.signatureAgent] ?? null;
    return { class: 'signed-agent', agent: req.signatureAgent, operator: claimed?.operator ?? req.signatureAgent,
      platform, evidence: 'signature' };
  }

  if (claimed) {
    const compiled = rules.ranges.get(claimed.ipRanges);
    let evidence = 'ua-only';
    if (req.signature === 'invalid') evidence = 'invalid-signature';
    else if (compiled) evidence = inRanges(req.ip, compiled) ? 'ip-range' : 'spoofed';
    // 2. A user agent we can disprove is not that agent. Count it as an unknown bot.
    if (evidence === 'spoofed' || evidence === 'invalid-signature') {
      return { class: 'other-bot', agent: claimed.token, operator: null, platform: null, evidence };
    }
    // 3. A documented agent, confirmed by its IP range or (weaker) by its user agent alone.
    return { class: claimed.purpose, agent: claimed.token, operator: claimed.operator,
      platform: claimed.platform, evidence };
  }

  // 4. Self-declared automation we have no rule for, then everything else.
  if (BOT_HINT.test(ua) || !ua) return { class: 'other-bot', agent: null, operator: null, platform: null, evidence: 'none' };
  return { class: 'unknown', agent: null, operator: null, platform: null, evidence: 'none' };
}
```

A few decisions in this function deserve a word.

A claim we can disprove becomes `other-bot`, not the crawler it claims to be. That keeps a spoofed "GPTBot" out of OpenAI's numbers, which matters as soon as anyone computes a ratio per platform. It still keeps the claimed token and the evidence `spoofed`, because "how many requests pretend to be GPTBot?" is a good question for the security team.

### The report

Let's have a look at what it prints. The report counts requests per label, the HTML pages among them and the 403 and 429 responses, lists every named agent with its evidence, and computes per platform the crawls, user-triggered fetches, agent visits, referrals and the crawl-to-refer ratio. To try it without a production log, generate the synthetic week first:

```sh
cd chapters/13-measuring-agent-traffic
node make-synthetic-log.mjs
node report.mjs fixtures/synthetic-access.jsonl
```

The generator writes 2,000 requests from 26 October to 1 November 2026, in both formats, with a mix of visitors I invented for the demo: people with referrers from Google, ChatGPT, Perplexity, Claude and Bing, crawlers from inside their published ranges, a signed ChatGPT agent, a fake GPTBot from a documentation address range and a Python script that gets rate-limited. Listing 13.2 is the report.

**Listing 13.2** Output of `node report.mjs fixtures/synthetic-access.jsonl` (synthetic data, not real traffic)

```text
Requests: 2000 (2026-10-26T00:00:05.839Z to 2026-11-01T23:55:37.275Z)

By class                requests   share   HTML   403  429
  signed-agent                55    2.8%     33     0    0
  training                   578   28.9%    565     0    0
  search                     429   21.4%    417     0    0
  user-fetch                 100    5.0%     96     0    0
  browsing-agent              51    2.5%     50     0    0
  other-bot                  146    7.3%    112     0   29
  unknown                    641   32.0%    376     0    0

Agents by evidence
  GPTBot                 training        ip-range              329
  ClaudeBot              training        ip-range              249
  Googlebot              search          ip-range              179
  OAI-SearchBot          search          ip-range              101
  bingbot                search          ip-range               77
  GPTBot                 other-bot       spoofed                76
  PerplexityBot          search          ip-range               72
  ChatGPT-User           user-fetch      ip-range               71
  https://chatgpt.com    signed-agent    signature              55
  Google-Agent           browsing-agent  ip-range               51
  Perplexity-User        user-fetch      ip-range               29

Platforms (HTML pages)  crawls  user fetches  agent visits  referrals  crawl-to-refer
  anthropic                242             0             0          5  48.4 : 1
  google                   176             0            50        107  1.6 : 1
  microsoft                 74             0             0         11  6.7 : 1
  openai                   421            67            33         22  19.1 : 1
  perplexity                69            29             0          6  11.5 : 1
```

Let's read it as a team would. The training crawlers made 28.9% of the requests and the search crawlers 21.4%. 76 requests (almost 4% of the week) claimed to be GPTBot from the wrong network, and the classifier filed them under `other-bot`. The signed ChatGPT agent made 55 requests, and some of them were booking form posts. And the platform table shows the number every product manager eventually asks for: how much each platform takes compared with what it sends back.

## What they get: checking the policy against the log

Chapter 4 wrote a policy for Nordlys Cabins: search crawlers may read the public pages, training crawlers may read nothing, assistants acting for a person may use the booking flow but not the account pages. A policy in robots.txt is a request, so the log is where you find out whether it is respected and whether your own server enforces what it should.

**Training crawlers fetching pages.** With `Disallow: /` for GPTBot and ClaudeBot, a compliant training crawler should fetch your robots.txt and little else. If the report shows them on cabin pages, either the policy changed recently (OpenAI says robots.txt changes take about 24 hours to take effect for search, and Perplexity says up to 24 hours), or the request is not who it claims to be, or a crawler is ignoring the rule.[^ch13-2] The evidence column tells you which of the last two you are looking at. With the JSON output of the classifier, one `jq` line lists the pages:

**Refusals you did not intend.** A 403 to a verified search crawler means your pages drop out of that platform's answers. It usually comes from a WAF rule or a CDN bot setting that is stricter than your robots.txt. Compare the 403 column for `search` with your intent. For context, Radar showed 16% of requests from AI bots answered with 403 across Cloudflare's network in the week to 2 November 2026.

**Rate limits that hit the wrong group.** Chapter 4 gave verified agents their own rate-limit bucket. If the 429 column grows for `user-fetch` or `signed-agent`, people who asked an assistant about your cabins are getting errors. If it grows for `other-bot`, the limits are doing their job, which is what the synthetic week shows for the Python script.

## Counting tool calls, not only pages

Pages are only part of the story on an agent-ready site. Agents that use the API from Chapter 8 or the MCP server from Chapter 8 never request an HTML page, and for them the useful unit is the tool call: which tool, how often, how many errors.

The MCP revision of 28 July 2026 made this much easier at the HTTP layer. It requires two request headers on every Streamable HTTP POST, `Mcp-Method` (for example `tools/call`) and `Mcp-Name` (for a `tools/call`, the name of the tool).[^ch13-3] Before that, counting MCP tool calls meant parsing JSON-RPC bodies. Now a web server can log them like any other header. Here is an nginx log format that writes the JSON variant our classifier reads, plus the two MCP headers:

WebMCP tool calls happen inside the page, so the server never sees them as separate requests. If you want to count them, the tool's handler can send a small event to your analytics endpoint, the same way you would count a button click. Chapter 9 registers the Nordlys tools, and that is the place to add it. Keep the event free of personal data: the tool name, the outcome and the page are enough.

## Referrals: what comes back

So far we counted what agents take. The other half is what they give back, and the main signal is old and humble: the `Referer` header.

When a person clicks a link in an AI answer, the browser usually sends the address of the page they came from. With the default policy most sites and browsers use (`strict-origin-when-cross-origin`, which is also what Nordlys sends) a cross-site request carries only the origin, such as `https://chatgpt.com/`, but the origin is all we need to name the platform. Our classifier matches referrer host names against a short list per platform. A real deployment will want a longer list (regional Google domains, Copilot, Gemini) and should keep it as data, as we did.

And here is the honest limit of referrals. They measure the part of the agentic web that still ends with a person on your page. A user-triggered fetch answers a question and sends nobody. An agent that books through your API or MCP server never loads a page at all. For those visitors, the outcome is not a referral. It is a booking, a quote, a completed tool call, and you measure it at the place where it happens, which we do in Nordlys Cabins below.

## Crawl-to-refer: the ratio everyone quotes

In July 2025 Cloudflare added a metric to Radar that put a number on a feeling many publishers had: the crawl-to-refer ratio. In Cloudflare's definition, it is the number of HTML page requests from a platform's crawler user agents divided by the number of HTML page requests whose `Referer` header contains a host name of that platform.[^ch13-4] In simple words: how many pages a platform takes for every visitor it sends back.

Two cautions before you put these numbers on a slide. First, they move a lot. The same Radar page showed Perplexity down 24.9% and OpenAI down 24% from the week before, and Anthropic up 8.4%. Always give the date and the period. Second, they describe Cloudflare's network, which is large but not the web, and the platforms' own mix of crawlers. Your site is not an average.

## Radar as context, not as your numbers

Cloudflare Radar's AI Insights page is the largest public, regularly updated view of AI traffic, and I quote it a lot in this book. It is also easy to misuse, so here is how I suggest a team uses it.[^ch13-5]

## Hands-on: agent analytics inside Nordlys Cabins

> **Hands-on:** This section adds the `13-agent-analytics` layer to Nordlys Cabins: a request log in the JSON format of the classifier, labels for every request and booking, and a dashboard at `/__agents`. If you do not write code, look at Figure 13.2 for the flow and continue with "Outcomes and KPIs per role".

The layer reuses the classifier from the previous section (it imports `lib/classify.mjs` and `lib/report.mjs` from `chapters/13-measuring-agent-traffic/`), so the dashboard and a report on exported logs always agree. Figure 13.2 shows where it sits in the request pipeline.

![Figure 13.2 — Where the analytics layer sits. Layer 15 verifies a Web Bot Auth signature, layer 19 classifies the request before the site handles it, and after the response it writes a JSON log record. A booking made during the request is attributed to the class of the visitor that made it.](images/figure-13-2.png)

### Reading the dashboard as a team

A dashboard earns its place when people with different jobs read the same table and each takes something away. Here is how I would walk a Nordlys team through `/__agents` after a week in production.

The **requests by kind of visitor** table is the security engineer's first stop. A growing `other-bot` row is normal on any public site, but a sudden jump, especially one that comes with many spoofed claims in the second table, is worth an alert. The product manager reads the same table for the `user-fetch`, `browsing-agent` and `signed-agent` rows, because those are people using an assistant to look at Nordlys right now.

The **bookings** table is the one I would put on the wall. If, after a month, it shows a handful of bookings from `signed-agent` and `user-fetch`, that is the first real evidence that the work of Chapters 8 and 11 reaches customers. If it shows none while the other tables show plenty of agent visits, the agents look but do not book, and the eval suite from Chapter 12 is the place to find out where they fail.

### Logs are personal data

One more thing before we look at KPIs. An access log with IP addresses and booking references is personal data under the GDPR, and Chapter 11 covered what that means for retention, purpose and transparency. For agent analytics, two habits keep you on the safe side. Keep the raw log only as long as you need it for security and debugging, and keep the aggregates (counts per class, per platform, per day) for the long-term charts. And do not use the analytics log to build profiles of people: the point of this layer is to understand agents, and the `unknown` bucket, which is mostly people, only needs to be counted.

## Outcomes and KPIs per role

A dashboard full of request counts is easy to build and easy to ignore. What makes agent analytics useful is a small set of numbers that each role on the team owns. The list below is my proposal, not an industry standard, and it reuses what earlier chapters built: the graders from Chapter 2 on, the eval suite from Chapter 12, the identity labels from Chapter 4 and the bookings from this chapter.

| Role | KPI | Where it comes from | Why it matters |
| --- | --- | --- | --- |
| Product manager | Agent-originated bookings per week, and their cancellation rate compared with other bookings | layer 19 bookings by class | the only number that ties agent-readiness to revenue |
| Product manager | Task success rate of the eval suite per agent type | the evals in Chapter 12 | whether agents can actually do the job |
| Content and SEO | Referrals per AI platform, and crawl-to-refer per platform over time | classifier report, GA4 AI Assistant channel | which platforms send readers back, input for the Chapter 4 policy |
| Content and SEO | Most-fetched pages by user-triggered fetchers | classifier report, top paths | these pages are your de facto answers, so keep them accurate |
| Developers | Error rate and p95 latency of agent-facing endpoints (`/api/v1`, `/mcp`, WebMCP tools), rate-limit hits | server metrics, 429 counts | agents give up quickly on slow or failing tools |
| Architects | Share of agent traffic with strong evidence (signature or IP range) | classifier evidence column | how much of the agent traffic you can trust and serve differently |
| Security | Spoofed claims and invalid signatures per day, with alerts on spikes | `other-bot` with evidence `spoofed` or `invalid-signature` | false claims are the first sign of scraping that hides behind good names |
| QA | Lighthouse agentic score per key template, and the isitagentready level | CI (Chapter 12) | readiness should not regress between releases |
| Analytics | 403 and 429 share per class, compared with Radar's baseline | classifier report, Radar | whether the server enforces the policy you wrote |
| Designers | Completion rate of agent-assisted forms (declarative WebMCP submissions that succeed) | Chapter 9 tool events | forms that agents fail are often forms people fail too |

Bottomline: pick three or four KPIs, not ten. In my experience the first one (agent-originated bookings) does more for the budget conversation than all the others together, because it answers the question from the planning meeting with a number of bookings. If it is small today, that is fine. It is a baseline, and the next chapter is about keeping it honest as the standards underneath it move.

## Summary

- Measure three questions: who visits, what they get, and what comes of it. Sort log lines on an evidence ladder (signature, published ranges, reverse DNS, user agent), and keep an honest unknown bucket.
- Check the policy against the log every month, count tool calls and not only pages, and treat referrals and crawl-to-refer ratios as context with known limits. Radar's numbers describe the web, not your site.
- Attribute bookings to the kind of visitor that made them, at the place where the booking happens, because an agent that books through an API never loads a page and never sends a referral.
- Pick three or four KPIs per team, review them monthly, and remember that access logs are personal data.

**What each role takes from this chapter**

| Role | What to do next |
| --- | --- |
| Analytics | Build the classifier report, keep the unknown bucket honest, and review it monthly. |
| Content and SEO | Read referrals and crawl-to-refer per platform as context, and feed them into the Chapter 4 policy. |
| Product managers | Own agent-originated bookings and their cancellation rate. |
| Security | Watch spoofed claims and invalid signatures, and alert on spikes. |
| Architects | Track the share of agent traffic with strong evidence, because that share decides what you can serve differently. |


[^ch13-1]: Claude Help Center, "Get started with Claude in Chrome", https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome, Google, "The new era of browsing: Putting Gemini to work in Chrome", https://blog.google/products-and-platforms/products/chrome/gemini-3-auto-browse/, and Microsoft Support, "Browse with Copilot", https://support.microsoft.com/en-us/edge/copilot/browse-with-copilot (all retrieved November 2026).
[^ch13-2]: OpenAI, "Overview of OpenAI Crawlers", https://platform.openai.com/docs/bots, and Perplexity, "Perplexity Crawlers", https://docs.perplexity.ai/docs/resources/perplexity-crawlers (both retrieved November 2026).
[^ch13-3]: Model Context Protocol, "Key Changes" for revision 2026-07-28 (SEP-2243), https://modelcontextprotocol.io/specification/2026-07-28/changelog (retrieved November 2026).
[^ch13-4]: Cloudflare blog, "The crawl before the fall… of referrals: understanding AI's impact on content providers", https://blog.cloudflare.com/ai-search-crawl-refer-ratio-on-radar (retrieved November 2026).
[^ch13-5]: Cloudflare Radar, "AI Insights", https://radar.cloudflare.com/ai-insights, traffic widgets for 26 October to 2 November 2026 (retrieved 2 November 2026).
