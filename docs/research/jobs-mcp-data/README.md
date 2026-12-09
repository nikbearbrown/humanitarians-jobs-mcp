# What should the Humanitarians Jobs MCP return?

*Research drafts, 2026-12-08, branch `research/jobs-mcp-data`. Answers the prompt in [docs/prompts/claude-code-jobs-data-research.md](../../prompts/claude-code-jobs-data-research.md). Read-only research: nothing was implemented, deployed, published or changed in any data source. **None of the proposed tools exists.***

## Executive summary

**The decision.** The first useful version returns three things, all backed by data we hold today:

1. **Job categories.**
   - A family, then a SOC 2018 occupation group, then title variants.
   - Ambiguous titles ("analyst", "research scientist") return choices, not a merged list.
   - Source: the jobs-data title index (459 broad groups, 48,718 titles).
2. **Individual jobs.**
   - Title, employer, link, location, work arrangement and pay where the board states them, and dates.
   - An honest status: listed at the last check, not rechecked because the board failed, or removed from the board.
   - Source: the ai-jobs collector, which reads 714 job boards daily.
3. **Companies, by ID or exact name.**
   - Verified job-board pointers, and the categories each company hires for now.
   - Leads in the format the private ai-jobs companion already reads.

Every answer names its snapshot, how it matched, and what it covers. Every noteworthy field says whether the source stated it, we verified it, a named rule inferred it, or it's unknown.

**Evidenced today but not yet publishable.** The posting rows live only on the collection server, which keeps 7 days. The dated file also leaves out 1,183 open postings from boards that failed to load. The category index sits in a private repo. **Nik needs to approve a facts-only posting release and the index before anything is served.**

**What must wait:**

| Waits | On |
|---|---|
| Finding companies by type, size or stage | A typed source. Only 34 employers have an organization type, 5 have a size, none is marked public |
| H-1B filing evidence | Redoing the employer matching with FEIN help and human review. Today's 72,522 matched LCA rows are an exact-name match, unreviewed, with known false matches such as franchisees counted as the brand |
| A posting's own sponsorship statement, and its requirements | A rule for extracting labels, not text, from ads at collection time. Ad text is hashed and isn't held |
| Occupation context (O*NET 31.0 education, experience, job zones) | Packaging with attribution. The data is held; this is the nearest of the four |

**One limit to plan around.** About 2,500 postings appear and 2,700 disappear each day. Reloading all 84,000 into D1 daily would exceed the free plan's 100,000 rows written per day. The contracts propose weekly snapshots plus small daily updates, to be measured.

## The drafts

| File | What it holds |
|---|---|
| [source-inventory.md](source-inventory.md) | Every dataset that could feed the server: where it is, its revision, what one row is, coverage, method, whether it may be served, and gaps. Includes a field-by-field data dictionary |
| [question-bank.md](question-bank.md) | 48 questions: 18 for the first version, 12 for the second release, 12 later, 6 refused. Each with result type, filters, fields, sources, ambiguity and the honest fallback |
| [recommended-contracts.md](recommended-contracts.md) | Six tools to ship first and four for later. JSON for categories, jobs, companies, filing evidence, requirements and lead handoff. Statuses, errors, D1 indexes, pagination and the write budget. A worked requirements example, run through the ai-jobs gap checker |
| [validation-plan.md](validation-plan.md) | 86 hand-checked cases in 11 groups, how to rerun them, and what to measure |

## Decisions for Nik

The full list is the last section of [recommended-contracts.md](recommended-contracts.md#12-decisions-needed). The first two unblock everything else:

1. Publish a facts-only posting release (company, title, location, dates, link, plus the stated arrangement, workplace and pay fields), and fix the dated file that leaves out the carried-forward postings.
2. Serve the jobs-data title index. Its contents are public BLS data and O*NET (CC BY 4.0), but the repo is private.
