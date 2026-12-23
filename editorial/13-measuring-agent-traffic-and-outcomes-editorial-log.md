# Editorial log: Chapter 13 (v3.0.0)

- New chapter, split out of the v2.0.0 Chapter 12, "Testing and measuring in production". Sections carried over unchanged in substance: "Three questions worth measuring" through "Outcomes and KPIs per role", which is the measuring half of that chapter (about 3.8k words).
- New: the opening, which places the chapter between the testing of Chapter 12 and the standards of Chapter 14 and says why it starts from three questions rather than from a chart; the "This chapter covers" list; the summary; and the closing checklist by role.
- Two references inside the carried text were corrected, because the eval suite and the CI pipeline now live in Chapter 12: "the eval suite from earlier in this chapter" became "the eval suite from Chapter 12", and the same for the two KPI rows that point at CI.
- Figures: the evidence ladder and the analytics-layer diagram, formerly 12.4 and 12.5, are now 13.1 and 13.2, with their SVG sources renamed `figure-13-1.svg` and `figure-13-2.svg`. Listings 12.4 and 12.5 (the classify function and the report output) are now 13.1 and 13.2.
- The classifier and the analytics layer now live in `chapters/13-measuring-agent-traffic/` and `nordlys-cabins/layers/13-agent-analytics/` of the demos repository, and every path in the chapter follows.
- One row added to the validation table recording the 23 December 2026 re-check: the Cloudflare crawl-to-refer post is reachable and still defines the ratio as the chapter does; the ratios themselves are the book's 2 November 2026 readings and were not re-measured.
