# Cloudflare support for the Jobs MCP

The pilot runs on Cloudflare: a stateless Worker at `/mcp` reading a D1 index (see [architecture](architecture.md)). It is designed to stay on the free plan. This page records Cloudflare programs that could cover hosting **after the MVP works**, so we know where to go when free quotas get tight. Checked December 8, 2026 on Cloudflare's own pages. Nothing has been applied for.

**When to use this:** only after the first implementation milestone is met. That means the three tools work over D1, the preview deployment has passed a real client test, and CPU and D1 reads have been measured on an approved data slice. Every program below asks for a live site, and the measurements tell us what we actually need.

## Programs

| Program | Fit for Humanitarians AI | What it would cover for the Jobs MCP |
| --- | --- | --- |
| [Project Galileo](https://www.cloudflare.com/galileo/) | **Possible.** For public-interest organizations working in the arts, human rights, civil society, journalism or democracy. It is unclear whether a nonprofit building public jobs data counts as civil society. | Free Business-plan features: DDoS protection, web application firewall, CDN, SSL, Workers, Zero Trust Access. Protects the public `/mcp` route and jobs.humanitarians.ai. It is not usage credits, so it may not lift Workers or D1 quotas. Confirm what "Workers" includes before relying on it. |
| [Cloudflare for Startups: nonprofit track](https://blog.cloudflare.com/expanding-startups-for-nonprofits/) | **Closed.** Offered registered 501(c)(3)s up to $250,000 in credits for usage-based services. The window closed December 1, 2025, and the current startups page does not mention it. | Would cover Workers, D1, R2 and similar usage. Ask startups@cloudflare.com whether it will reopen. |
| [Cloudflare for Startups](https://www.cloudflare.com/startups/) | **Not eligible.** For-profit companies only, funded within the last 12 months. Do not apply as Humanitarians AI. | Credits for Workers, D1, KV, Queues, Vectorize, Pages and capped R2: $10,000 if bootstrapped; $100,000 or $350,000 only with funding from a Cloudflare partner investor. Credits last one year, then Cloudflare bills the card on file. Workers AI and AI Gateway are not covered. |

## What to have ready

- The live preview URL and a working connector test, with the client and version recorded.
- Measured Worker requests, CPU per request, and D1 rows read and written per day, against the free limits in the [architecture](architecture.md#budget-and-safeguards).
- A plain description of who uses the service and why it serves the public: free, read-only, source-linked tech and STEM job data that people query through their own AI assistant.
- For Galileo: the live domain, mission, nonprofit status, and why the site could be a target.

The [Humanitarians AI grants list](https://github.com/nikbearbrown/hai-grants/blob/main/watchlist/rolling-funders.md) tracks the same programs.
