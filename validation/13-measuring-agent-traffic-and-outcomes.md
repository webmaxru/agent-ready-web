## Chapter 13: Measuring agent traffic and outcomes

v3.0.0, 2026-12-23. New chapter, split out of the v2.0.0 Chapter 12. Rows are carried unchanged from that table, with the status, source and retrieval date they were validated with.

| # | Claim / API / listing (short) | Status | Source URL | Retrieved | Note | v1 row |
|---|---|---|---|---|---|---|
| 1 | Anthropic ClaudeBot, Claude-SearchBot, Claude-User; bots.json | VERIFIED | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | 2026-11-02 | R4 fact 4 | v1 ch19 #5 |
| 2 | Perplexity PerplexityBot + Perplexity-User, both IP JSON URLs | VERIFIED | https://docs.perplexity.ai/docs/resources/perplexity-crawlers | 2026-11-02 | read this session: perplexity-user.json listed | v1 ch19 #6 |
| 3 | Google-Agent UA token and user-triggered-agents.json | VERIFIED | https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers | 2026-11-02 | UA string read this session | v1 ch19 #7 |
| 4 | Googlebot common-crawlers.json + reverse DNS names crawl-***.googlebot.com, geo-crawl-***.geo.googlebot.com, google.com / gae.googleusercontent.com | VERIFIED | https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests | 2026-11-02 | R4 fact 8 | v1 ch19 #8 |
| 5 | bingbot range file at bing.com/toolbox/bingbot.json | VERIFIED (file) | https://www.bing.com/toolbox/bingbot.json | 2026-11-02 | the range file was read; the text cites only the file, not a Bing help page | v1 ch19 #9 |
| 6 | GPTBot/1.4, OAI-SearchBot/1.4, 'version may change'; robots.txt marker in UA | VERIFIED | https://platform.openai.com/docs/bots | 2026-11-02 | R4 fact 3 | v1 ch19 #10 |
| 7 | Nine range files: creationTime 2 Nov 2026 (Google) back to Jan 2026 (OAI-SearchBot), Bing Jan 2024; ChatGPT-User 235 prefixes, Anthropic 14 | VERIFIED | demos chapters/19-measuring-agent-traffic/ip-ranges/2026-11-02/SOURCES.md | 2026-11-02 | fetched by me | v1 ch19 #11 |
| 8 | Anthropic: IP blocking 'may not work correctly or persistently guarantee an opt-out' | VERIFIED | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | 2026-11-02 | R4 fact 4 | v1 ch19 #12 |
| 9 | Web Bot Auth = RFC 9421 signatures + Signature-Agent | VERIFIED | https://www.ietf.org/archive/id/draft-ietf-webbotauth-httpsig-protocol-01.txt | 2026-11-02 | R3 5.1 | v1 ch19 #13 |
| 10 | OpenAI key directory at chatgpt.com/.well-known/http-message-signatures-directory | VERIFIED | https://chatgpt.com/.well-known/http-message-signatures-directory | 2026-11-02 | fetched 200 this session | v1 ch19 #14 |
| 11 | Google experiments with agent.bot.goog; 'We don't sign every request' | VERIFIED | https://developers.google.com/crawling/docs/crawlers-fetchers/web-bot-auth | 2026-11-02 | R3 5.9/5.10 | v1 ch19 #15 |
| 12 | Combined log format has no signature field | VERIFIED | demo test 'the report on the synthetic week adds up' | 2026-11-02 | design fact of the format | v1 ch19 #16 |
| 13 | Claude in Chrome, Gemini in Chrome, Copilot in Edge run in the person's browser; requests carry the person's UA/cookies/IP | OPINION (inference from product docs) | ch01 footnote 8 sources | 2026-11-02 | phrased 'as far as their documentation shows' | v1 ch19 #17 |
| 14 | Referrer-Policy strict-origin-when-cross-origin sent by Nordlys | VERIFIED | demos nordlys-cabins/LAYERS.md (base headers) | 2026-11-02 |  | v1 ch19 #18 |
| 15 | GA4 AI Assistant channel; AI Overviews/AI Mode count as Organic Search | VERIFIED | https://support.google.com/analytics/answer/9756891 | 2026-11-02 | R4 fact 11 | v1 ch19 #20 |
| 16 | Crawl-to-refer definition (Jul 2025) | VERIFIED | https://blog.cloudflare.com/ai-search-crawl-refer-ratio-on-radar | 2026-11-02 | R4 fact 9; title read this session | v1 ch19 #21 |
| 17 | Jul 2025 ratios: Anthropic 38,065.7:1 (286,930.1 Jan), OpenAI 1,091.4:1, Perplexity 194.8:1, Microsoft 40.7:1 | VERIFIED | https://blog.cloudflare.com/crawlers-click-ai-bots-training | 2026-11-02 | R4 fact 10 | v1 ch19 #22 |
| 18 | Radar week to 2 Nov 2026: Perplexity 4.9K:1 (-24.9%), OpenAI 1.4K:1 (-24%), Anthropic 540.8:1 (+8.4%), Google 4.8:1 | VERIFIED | https://radar.cloudflare.com/ai-insights | 2026-11-02 | R1 §3 fact 24 (rendered page read by R1) | v1 ch19 #23 |
| 19 | Radar client types: non-AI bot 54.4%, human 35.5%, AI bot 6%, mixed 4.1% | VERIFIED | https://radar.cloudflare.com/ai-insights | 2026-11-02 | R1 fact 23 | v1 ch19 #24 |
| 20 | Radar crawl purpose: training 41.4, training&search 41.3, search 12.3, user action 3.7, undeclared 1.3 | VERIFIED | https://radar.cloudflare.com/ai-insights | 2026-11-02 | R1 fact 18 | v1 ch19 #25 |
| 21 | Radar status to AI bots: 200 59.6, 403 16, 404 7.5, 301 5.9, 429 2.6 | VERIFIED | https://radar.cloudflare.com/ai-insights | 2026-11-02 | R1 fact 22 | v1 ch19 #26 |
| 22 | Radar content types HTML 73.2%, Markdown <0.1% | VERIFIED | https://radar.cloudflare.com/ai-insights | 2026-11-02 | R1 fact 20 | v1 ch19 #27 |
| 23 | Radar API needs token; adoption data weekly on Mondays | VERIFIED | https://developers.cloudflare.com/changelog/post/2026-04-17-radar-ai-insights-updates/ | 2026-11-02 | R1 facts 27-28 | v1 ch19 #28 |
| 24 | Cloudflare AI Crawl Control metrics; referrals paid plans only | VERIFIED | https://developers.cloudflare.com/ai-crawl-control/features/analyze-ai-traffic/ | 2026-11-02 | R4 fact 12 | v1 ch19 #29 |
| 25 | Cloudflare: signed agents folded into Verified bots 1 Jul 2026, Direct vs Intermediary | VERIFIED | https://developers.cloudflare.com/bots/concepts/bot/verified-bots/ | 2026-11-02 | R3 5.11 | v1 ch19 #30 |
| 26 | Vercel AI bots ruleset (training/search/user-initiated), verified bots directory, chatgpt-user/chatgpt-operator ai_assistant, rDNS + Web Bot Auth | VERIFIED | https://vercel.com/docs/bot-management | 2026-11-02 | R4 fact 13 | v1 ch19 #31 |
| 27 | AWS WAF Web Bot Auth 21 Nov 2025, verified WBA bots allowed by default; CloudFront + regional | VERIFIED | https://aws.amazon.com/about-aws/whats-new/2025/11/aws-waf-web-bot-auth-support/ | 2026-11-02 | R3 5.15/5.16 | v1 ch19 #32 |
| 28 | OpenAI robots changes ~24 h for search; Perplexity up to 24 h | VERIFIED | https://platform.openai.com/docs/bots ; https://docs.perplexity.ai/docs/resources/perplexity-crawlers | 2026-11-02 | R4 facts 2, 5 | v1 ch19 #33 |
| 29 | MCP 2026-07-28 requires Mcp-Method and Mcp-Name on Streamable HTTP POST (SEP-2243) | VERIFIED | https://modelcontextprotocol.io/specification/2026-07-28/changelog | 2026-11-02 | read this session | v1 ch19 #34 |
| 30 | nginx log_format escape=json, $http_<name>, $sent_http_content_type | VERIFIED | https://nginx.org/en/docs/http/ngx_http_log_module.html | 2026-11-02 | standard nginx variables; config not run on this box | v1 ch19 #35 |
| 31 | GDPR: IP addresses in logs are personal data (pointer to Ch17) | OPINION / see Ch17 | Chapter 17 validation | 2026-11-02 | not legal advice | v1 ch19 #36 |
| 32 | KPI table | OPINION | R4 §4 'Proposed KPIs' | 2026-11-02 | labelled as proposals | v1 ch19 #37 |
| 33 | Listing 19.1 agents.json lines 1-20 | VERIFIED | demos chapters/19-measuring-agent-traffic/agents.json | 2026-11-02 | byte-identical excerpt | v1 ch19 #38 |
| 34 | Listing 19.2 classify.mjs lines 21-55 | VERIFIED | demos chapters/19-measuring-agent-traffic/lib/classify.mjs | 2026-11-02 | byte-identical excerpt | v1 ch19 #39 |
| 35 | Listing 19.3 report output | VERIFIED | output of node report.mjs fixtures/synthetic-access.jsonl (Node 22.23.2) | 2026-11-02 | synthetic data, labelled | v1 ch19 #40 |
| 36 | Listing 19.4 layer index.js lines 36-63 | VERIFIED | demos nordlys-cabins/layers/19-agent-analytics/index.js | 2026-11-02 | byte-identical excerpt | v1 ch19 #41 |
| 37 | jq output of training topPaths | VERIFIED | run on the synthetic log | 2026-11-02 | real output | v1 ch19 #42 |
| 38 | MCP 2026-07-28 removed session handshake (stateless core) | VERIFIED | https://modelcontextprotocol.io/specification/2026-07-28/changelog | 2026-11-02 | FACTS §MCP; SEP-2575 | v1 ch20 #1 |
| 39 | Cloudflare folded signed agents into Verified bots 1 Jul 2026 | VERIFIED | https://developers.cloudflare.com/bots/concepts/bot/verified-bots/ | 2026-11-02 | R3 5.11 | v1 ch20 #2 |
| 40 | WebMCP outputSchema merged 2 Nov 2026 (PR #254), report dated 2 Nov 2026 | VERIFIED | https://github.com/webmachinelearning/webmcp/pull/254 | 2026-11-02 | R3 §4 | v1 ch20 #3 |
| 41 | Lighthouse category 'still under development and subject to change'; added v13.2.0 May 2026 | VERIFIED | https://github.com/GoogleChrome/lighthouse (agentic-browsing-config.js, releases) | 2026-11-02 | R1 §5 | v1 ch20 #4 |
| 42 | Tools, Not Clicks v1.0.0 tag 15 Oct 2026; v2.0.0 release 2 Nov 2026 | VERIFIED | https://github.com/webmaxru/webmcp-book | 2026-11-02 | GitHub API: tag commit date, release published_at | v1 ch20 #5 |
| 43 | WebMCP status: 'It is not a W3C Standard nor is it on the W3C Standards Track.' | VERIFIED | https://webmachinelearning.github.io/webmcp/ | 2026-11-02 | verbatim | v1 ch20 #6 |
| 44 | Internet-Drafts valid max six months; webbotauth -01 expires 2 May 2027; 'work in progress' | VERIFIED | https://www.ietf.org/archive/id/draft-ietf-webbotauth-httpsig-protocol-01.txt | 2026-11-02 | verbatim boilerplate | v1 ch20 #7 |
| 45 | Browser stages flag / origin trial / shipped | VERIFIED | https://chromestatus.com/feature/5117755740913664 | 2026-11-02 | general Chrome process | v1 ch20 #8 |
| 46 | WebKit position oppose, Mozilla neutral on WebMCP | VERIFIED | https://github.com/WebKit/standards-positions/issues/670 ; https://github.com/mozilla/standards-positions/issues/1412 | 2026-11-02 | labels read via GitHub API | v1 ch20 #9 |
| 47 | W3C Rec track WD→CR→PR→REC; CG → WG with charter | VERIFIED | https://www.w3.org/policies/process/ | 2026-11-02 |  | v1 ch20 #10 |
| 48 | Strategy #560 WebML WG charter proposes WebMCP as 'tentative deliverable', open since 9 Jun 2026 | VERIFIED | https://github.com/w3c/strategy/issues/560 | 2026-11-02 | verbatim | v1 ch20 #11 |
| 49 | Strategy #576 Agentic Web WG charter, new WG, open since 28 Sep 2026 | VERIFIED | https://github.com/w3c/strategy/issues/576 | 2026-11-02 | GitHub API | v1 ch20 #12 |
| 50 | v3.0.0 re-check, 2026-12-23: Cloudflare's crawl-to-refer post is reachable and still defines the ratio as this chapter does; the ratios quoted are the book's 2 November 2026 Radar readings and were not re-measured. The chapter's claims keep their November 2026 dates; nothing in this change re-measured the book's data. | VERIFIED | https://blog.cloudflare.com/ai-search-crawl-refer-ratio-on-radar | 2026-12-23 | added for the v3.0.0 restructure | - |
