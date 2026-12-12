# SEO audit of sebastien-han.fr | 12 December 2026

This report and the accompanying CSV files record the site before the SEO fixes.

**The site needs work on discovery and content freshness.** Its strongest asset is a reachable archive of 373 posts backed by firsthand engineering experience. Fix the 37 pagination canonicals and 11 broken destinations first, then make the homepage's Rust AI gateway focus visible in search results. Publish one practical gateway walkthrough and expand the existing Rook on Multus talk to give each audience a useful entry point.

## Evidence and scope

I compared the [live sitemap](https://sebastien-han.fr/sitemap.xml) with a fresh Hugo 0.169.0 minified build. Both contain the same 401 URLs. The live homepage reports Hugo 0.161.1. [Page inventory](pages.csv) covers those 401 plus 37 pagination pages, excluding the page-one redirect and error template. Counts are from generated HTML. I checked representative live pages, redirects and every missing internal path found against the build. [Broken links](broken-links.csv) lists the live results. The external sample was limited to three GitHub links. The crawl followed HTML links from home, without executing scripts or checking fragment IDs.

I assumed the goal is to attract engineers interested in current Rust work while retaining Ceph and Rook readers. No Search Console, analytics, backlink index or keyword tool was connected. Search samples surfaced the [Ceph tag](https://sebastien-han.fr/tags/ceph/), [PG article](https://sebastien-han.fr/blog/2013/03/12/ceph-change-pg-number-on-the-fly/) and a PDF in a site-restricted query. That establishes some visibility. It cannot establish rankings, traffic trends or coverage of the entire index.

## On-page findings

| Page | Issue | Severity | Recommended fix |
|---|---|---|---|
| [Blog page 2](https://sebastien-han.fr/blog/page/2/) through page 38 | All 37 declare /blog/ canonical despite different articles. Page 2 confirmed live. | High | Use each paginator URL in layouts/partials/head.html. Check first, second and final pages against [Google's pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading). |
| [Homepage](https://sebastien-han.fr/) | Name-only title and job-title description omit the clear opening line about building AI gateways in Rust. | High | Keep the name and opening copy. Add the specialty to both search fields and link a guide from Praxis. |
| [Blog](https://sebastien-han.fr/blog/) | All 38 listings share a title, generic description and no H1. Repeated “Read more” anchors duplicate descriptive title links. | Medium | Add a visible H1, short topic introduction, page number in titles and descriptive accessible names on secondary links. |
| [Rook on Multus](https://sebastien-han.fr/blog/2021/10/14/KubeCon-North-America-Virtual-Storage-and-Networking-Rook-on-Multus/) | 26 body words. Like the other two latest posts, opens with event details and uses a date as the description. | High | Start with the networking decision, add a diagram, verified example, talk timestamps and explicit description. Keep the event date. |
| [Ceph benchmarks](https://sebastien-han.fr/blog/2012/08/26/ceph-benchmarks/) | 15 H1s. Across the archive 112 posts have multiple H1s. | Medium | Keep the template title as H1, use H2 for sections and H3 for subsections. Preserve heading IDs. |
| [Puppet article](https://sebastien-han.fr/blog/2013/03/25/ceph-puppet-modules/) and seven others | 11 distinct targets return 404, including three bare domains treated as relative URLs here. | High | Repair links using the CSV. Verify historical destinations before adding schemes. Restore two missing PDFs or remove dead download controls. |
| [Ceph tag](https://sebastien-han.fr/tags/ceph/) and archive | Generic snippet on a relevant search landing page. 12 post descriptions contain only dates, 185 exceed 160 characters and 106 post titles exceed 60. | Medium | Write unique summaries for popular pages first. Treat lengths as review flags, not ranking thresholds. Preserve dated mixed-case URLs. |
| Post images | 121 image occurrences have absent or empty alt text. | Medium | Describe informative diagrams, give decorative images empty alt text. Review manually before bulk changes. |

**Suggested homepage title**

Sébastien Han | Rust AI Gateways, Ceph and Kubernetes

**Suggested homepage description**

Explore Sébastien Han’s work on Rust AI gateways and model routing, then browse practical Ceph and Kubernetes guides, conference talks and open source projects.

**Verified link correction**

In the [Grizzly update](https://sebastien-han.fr/blog/2013/06/03/ceph-integration-in-openstack-grizzly-update-and-roadmap-for-havana/), change the slug from use-existing-rbd-images-and-put-it-into-glance to [use-existing-rbd-image-and-put-it-into-glance](https://sebastien-han.fr/blog/2013/05/07/use-existing-rbd-image-and-put-it-into-glance/). The singular form returned 200.

## Keyword opportunities

Demand and difficulty are editorial estimates based on query breadth, available search results and competing formats. Scores favor author expertise and reusable material. A dash means ranking unknown for every query. For precise estimates, connect Ahrefs or Semrush via MCP and use Search Console for actual impressions, clicks and average positions.

| Keyword | Role | Demand | Difficulty | Score | Rank | Intent | Format |
|---|---|---|---|---|---|---|---|
| Rust AI gateway | Primary | Medium | Moderate | High | – | Informational | Architecture guide |
| Rook Ceph Multus networking | Primary | Low | Moderate | High | – | Informational | Expand talk |
| How does an AI gateway route models? | Secondary | Medium | Moderate | High | – | Informational | Request trace |
| LLM provider fallback streaming | Secondary | Low | Moderate | High | – | Informational | Failure examples |
| Ceph RBD benchmark fio | Primary | Medium | Moderate | High | – | Informational | Reproducible lab |
| Praxis AI gateway tutorial | Primary | Low | Easy | High | – | Navigational | Maintainer walkthrough |
| Rook host networking vs Multus | Secondary | Low | Moderate | High | – | Informational | Decision table |
| How do token budgets work with SSE? | Secondary | Low | Moderate | Medium | – | Informational | Worked example |
| OpenAI Responses API model routing | Secondary | Medium | Hard | Medium | – | Informational | Annotated trace |
| Ceph public vs cluster network | Secondary | Medium | Moderate | Medium | – | Informational | Diagram |
| How to benchmark Ceph on Kubernetes | Secondary | Medium | Moderate | Medium | – | Informational | Lab |
| Rook Ceph Kubernetes storage | Primary | Medium | Hard | Medium | – | Informational | Topic hub |
| Rust reverse proxy for LLMs | Secondary | Medium | Moderate | Medium | – | Informational | Design notes |
| AI gateway vs reverse proxy | Secondary | Medium | Hard | Medium | – | Commercial | Comparison |
| Ceph performance tuning | Primary | High | Hard | Medium | – | Informational | Updated index |
| Best AI gateway | Primary | High | Hard | Low | – | Commercial | Defer broad comparisons |

## Content gaps and publishing order

197 posts have fewer than 300 body words including code. Some serve as talk bibliographies. Prioritize pages where readers need an explanation to act. All posts predate December 2025 by publication date. Last substantive edits are unknown.

| Priority | Query and format | Reader need and evidence | Effort |
|---|---|---|---|
| High | Rust AI gateway architecture guide | Discovery. [Praxis AI](https://github.com/praxis-proxy/ai) documents the project. Show one request from model name to provider choice, response and logs, with a tested version. | Multi-day |
| High | Rook Multus decision table and diagram | Evaluation. [Rook](https://rook.io/docs/rook/latest/CRDs/Cluster/network-providers/) covers configuration. Explain when dedicated networks help and link the [original talk](https://www.youtube.com/watch?v=zIS5qaG_HRw). | Half day for editorial update |
| High | Streaming fallback worked example | Implementation. Compare a failure before streaming with one after the first event. Show what the client receives and pin the version. | Multi-day |
| Medium | SSE budget accounting worksheet | Evaluation. [Cloudflare](https://blog.cloudflare.com/ai-gateway-spend-limits/) covers spending limits. Show what happens to usage accounting when a stream ends early. | Half day after testing |
| Medium | Ceph RBD benchmark lab | Implementation. [Ceph's fio article](https://ceph.io/en/news/blog/2014/rbd-ioengine-for-fio/) and the existing archive give context. Publish current hardware, versions, job files and raw results. | Multi-day |
| Medium | Ceph and Rook reading path | Discovery. Group existing posts by task and mark historical instructions. Link from the blog and relevant talks. | 1–2 hours for initial list |

Use the gateway guide as the parent for routing, streaming and accounting. Link each example back to the guide and upstream reference. Keep Ceph and Rook together under the separate reading path.

## Technical checklist

| Check | Status | Evidence and next step |
|---|---|---|
| HTTPS and redirects | Pass | HTTP apex and HTTPS www each reached the HTTPS apex in one redirect. |
| Crawl directives | Pass | [robots.txt](https://sebastien-han.fr/robots.txt) allows crawling. No noindex found on audited generated pages. Add a sitemap line for discovery. |
| Sitemap and indexation | Warning | 401 matching URLs. Homepage lastmod reflects 2021 despite newer topics. Set it from meaningful edits. Verify indexed URLs in Search Console. |
| Internal discovery | Warning | All posts reachable. 13 sitemap URLs outside the homepage link graph comprise /tags/, /categories/ and 11 category pages. Link useful indexes and consolidate redundant ones after checking traffic. |
| Canonicals | Fail | 373 post canonicals match. 37 pagination mismatches. |
| Links | Fail | 11 confirmed internal 404s. External GitHub profile and ceph-ansible returned 200. ceph-docker redirected once to ceph-container. |
| Mixed content | Fail | Six posts reference HTTP CompareNinja resources. Replace with local HTML tables and verify rendering. |
| Structured data | Warning | No JSON-LD observed on sampled site pages. Add ProfilePage with Person on home and BlogPosting on substantive articles using real dates. |
| Speed | Warning | Homepage HTML 44,927 bytes, local avatar about 201 KiB, external font stylesheet. Test responsive WebP and compare with baseline. No measured slowdown established. |
| Mobile | Warning | Viewport and 768px CSS rules present. Test menu, search, overflow and tap targets at 360px. |
| Core Web Vitals | Warning | No field or browser measurements. Check LCP for hero text/image, INP for search and CLS during font/image loading on mobile. |

## Competitor comparison

These are search competitors for the strongest existing talk opportunity. The same search surfaced the author's video, [OneUptime tutorial](https://oneuptime.com/blog/post/2026-03-31-rook-how-to-configure-multus-networking-for-rook-ceph/view) and [Rook reference](https://rook.io/docs/rook/latest/CRDs/Cluster/network-providers/). The personal talk page was absent from that sample. Search order varies. Counts below cover one page per site, using visible-text approximations from article or main HTML, including headings and code.

| Dimension | Sébastien Han | OneUptime | Rook | Winner |
|---|---|---|---|---|
| Keyword count | Unknown | Unknown | Unknown | Unmeasured |
| Multus content depth | 45 words including header | 894 words | 2,494 words | Rook by length |
| Publishing frequency | Last post Nov 2021 | Sample dated Mar 2026 | Versioned docs | OneUptime for dated recency only |
| Backlink signals | Speaker video | Tutorial format | Official reference | No referring-domain data |
| Technical score | Unscored, 8.8 KB HTML, no JSON-LD | Unscored, 312 KB, two JSON-LD blocks | Unscored, 92 KB, no JSON-LD | Smallest HTML here, speed unknown |
| SERP feature presence | Related YouTube result | Web result | Web result | No verified feature ownership |

## Action plan

| When | Action | Impact | Effort | Dependency |
|---|---|---|---|---|
| This week | Fix pagination canonicals and check all 38 generated URLs | High | 60–90 min | Hugo build |
| This week | Replace homepage metadata, add blog H1 and unique archive titles | High | 45 min | Confirm positioning |
| This week | Repair confirmed links with known destinations, unlink unresolved targets pending recovery | High | 60–90 min | CSV and access to slides |
| This week | Replace date-only descriptions and add a useful Multus introduction | Medium | 90 min | Talk notes |
| This week | Record current query/page clicks and impressions, inspect page 2 and top posts | Medium | 45 min | Search Console access |
| This quarter | Publish gateway guide and two linked examples | High | 4–6 days | Reproducible setup and reviewed traces |
| This quarter | Expand Multus and rerun benchmark lab | High | 3–5 days | Test cluster |
| This quarter | Clean up HTTP embeds, headings, alt text and archive navigation in batches | Medium | 2–4 days | Render checks and traffic priorities |
| This quarter | Add structured data, test mobile performance and automate link checks | Medium | 1–2 days | Browser tests and CI |

After publication, compare 28 days with the prior 28 by landing page and query family. Track non-brand impressions and clicks, click-through rate on rewritten pages and outbound clicks to Praxis if instrumented. Keep a separate Ceph baseline so gains in one topic cannot mask losses in the other.
