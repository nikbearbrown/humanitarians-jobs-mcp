# Pilot findings

Answers to Nik's three questions: which results you'd actually pursue, what was wrong or missing, and what you still had to do by hand. Testers use the [feedback form](feedback-form.md). Summaries go here without personal details.

## Round 0: build-time run (December 26, 2026)

One stand-in co-op search (robotics software, Boston, Summer–Fall 2027) and one interview-prep session, both run in Claude Code against the local Worker. Full transcript: [example-end-to-end.md](example-end-to-end.md).

**Results worth pursuing**
- Boston Dynamics: four software intern listings, each confirmed real through their public Workday search. The term isn't stated; the careers page says 6-month co-ops exist.
- GreenSight has a stated co-op program (4–6 months) but no current posting. Worth rechecking in January.
- *Chethan to confirm which of these he would actually pursue on his own search.*

**Wrong or missing**
1. **The opening check was partial on a paginated board.** The run read page 1 of 5 of Boston Dynamics' Workday list. It said so, but it missed *Atlas VLA Research Intern* and every listing with "Co-Op" in the title. For co-op seekers this matters. Possible fix: for Workday and similar boards, have the skill search the board for "co-op" and "intern" rather than reading the landing list.
2. **2 of 5 careers pages couldn't be verified** (Realtime Robotics, Tutor Intelligence): their job lists need JavaScript. The skill reported "couldn't verify" with the reason, as designed, but the user had to finish those by hand.
3. **The snapshot's route label lags reality for one organization.** Boston Dynamics' careers route is `not_verified` in the dataset (no link check recorded), yet it loaded and led to listings. The dataset could record a link check for it.
4. **Topic matching is mostly text matching.** Only 2 of 25 slice organizations (and 2 of 1,066 live) have a verified focus tag. Results are labeled `text_match` honestly, but a ranking based on tags would need research on focus tags.
5. **Labs mostly have no careers route.** 9 of 10 slice labs have `not_researched` routes, so lab targets end up "no route recorded" unless a parent route is researched.
6. **No listing states the co-op term.** Every listing had to be opened to check dates.

**Done by hand**
- Opening the two JavaScript-only job lists in a browser
- Reading pages 2–5 of a paginated board
- Checking each listing for the co-op term and dates
- Confirming the listing URLs: done here through Workday's public search JSON, outside the skill

**Interview prep:** one technical question (grid shortest path), an answer with a deliberate gap (no visited set), and feedback in the template that named the gap, gave a stronger outline and a realistic follow-up. It asked for role and stage first and didn't answer the question for the user.

## Round 1: Chethan's own search

*Pending.* Run the skill on your real target (see [SETUP.md](SETUP.md), part b), then fill in the three answers above. Keep personal details out of this file.

## Round 2: other testers

*Pending.* Summaries of returned [feedback forms](feedback-form.md): pursue / wrong or missing / by hand, one line each.
