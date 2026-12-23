# Editorial log: Chapter 12 (v2.0.0 draft)

- Sources: v1 Chapter 18 (testing, about 3.4k words kept), v1 Chapter 19 (measuring agent traffic, about 3.2k kept) and v1 Chapter 20 (the roadmap, the case study, where this is heading, about 1.5k kept). New: the opening plan, a short "Keeping up with the standards" pointer to Appendix B, "This chapter covers" and the Summary. Total 8,812 words.
- Cut from v1 ch18: the "what breaks" table, the robots/llms listings and output, the Lighthouse runner listing, three of four browser tests, the exploring tools, the eval code listings (18.11, 18.12), flaky-test detail, the workflow YAML and its verification notes, the graders.
- Cut from v1 ch19: the user-agent table, IP ranges, reverse DNS and signature detail (all in Chapter 4 now), the rules file and parser, the nginx log format, GA4 and tagged links detail, the crawl-to-refer figure, Radar figures, the vendor tools list, the analytics middleware code.
- Cut from v1 ch20: reading a status line and the standards bodies (Appendix B), versioning, Deprecation and Sunset with its listings, the watch list and its script, keeping agent knowledge fresh.
- Figures: 18.1 -> 12.1, 18.2 -> 12.2, 18.3 -> 12.3, 19.1 -> 12.4, 19.3 -> 12.5, 20.3 -> 12.6. Listings: 18.1, 18.2, 18.7, 19.2, 19.3 -> 12.1-12.5 (18.8, the Lighthouse output, was cut). Tables: 18.1 -> 12.1, 18.2 -> 12.2.

## v3.0.0 (2026-12-23)

- The chapter is the testing half of the old Chapter 12: sections "Two kinds of test" to "Who owns which test" are carried over, retitled, with a new opening that places it as the first of three closing chapters, a new summary and the role checklist. The measuring material moved to Chapter 13 and the standards material to Chapter 14.
- Table 12.1 was referred to in the text but missing from the v2.0.0 draft; the deterministic-versus-eval table is restored here.
- The pipeline now lives in `chapters/12-testing-agent-readiness/` of the demos repository, and every path in the chapter follows.
- Figures 12.1 to 12.3 and Listings 12.1 to 12.3 keep their numbers; the figure and listing sources for the moved material were renamed for Chapters 13 and 14.
