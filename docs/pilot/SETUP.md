# Pilot setup: Worker, client, skill and checks

The pilot has two parts:
- A read-only Jobs MCP Worker (`worker/`) serving a pinned 25-organization slice (`slice/`).
- The Job & Co-op Advisor skill (`skills/job-coop-advisor/`).

Humanitarians AI deploys the official pilot; nothing here needs access to that Cloudflare account.

**Requirements:** git, Python 3.10+, and Node 22.12+ (24 LTS or 26 recommended; wrangler warns on Node 25 but works). No Cloudflare login is needed for anything in parts a–c.

## a. Run the Worker locally with the slice

```sh
git checkout pilot/real-data-advisor
cd worker
npm ci
npm run db:seed:local   # loads ../slice/seed.sql into a local D1 database
npm run dev             # http://127.0.0.1:8787
curl http://127.0.0.1:8787/health
# {"status":"ok","snapshot_id":"pilot-slice-boston-robotics-ai-2026-12-18-v1","organizations":25,...}
```

The MCP endpoint is `http://127.0.0.1:8787/mcp` (stateless Streamable HTTP). `/health` does a real D1 read, so a missing or empty database answers `503 unavailable`.

To rebuild the slice from the pinned dataset (it fetches `jobs-mcp-dataset@088f51f` into `.cache/`), run `python3 scripts/build_slice.py`, then `npm run db:seed:local` again. The output should be byte-identical unless the selection rule changes. `slice/manifest.json` records the checksum.

## b. Tested client: Claude Code with the skill

This is the client the pilot actually tested (Claude Code 2.1.353, December 26, 2026). See the [end-to-end example](example-end-to-end.md).

1. Build the skill zip: `scripts/package_skill.sh` produces `dist/job-coop-advisor.zip`.
2. Unzip it into a workspace for your own search notes. Use a folder outside this repo, so résumés and shortlists never land in a shared repository:
   ```sh
   mkdir -p ~/job-search/.claude/skills && cd ~/job-search
   unzip /path/to/humanitarians-jobs-mcp/dist/job-coop-advisor.zip -d .claude/skills
   ```
3. Connect the MCP server. With the local Worker from part a running:
   ```sh
   claude mcp add --transport http jobs-pilot http://127.0.0.1:8787/mcp
   ```
   Or use a public deployment URL in place of the local one once Humanitarians AI provides it.
4. Start `claude` in `~/job-search` and type `help`.

Allow web fetch when asked: the skill reads official careers pages to check for openings. It writes `shortlist.md` and interview notes only in that workspace.

### Not yet tested: claude.ai web

claude.ai can't reach `127.0.0.1`, so it needs a public HTTPS deployment of the Worker. When one exists:
1. Upload `dist/job-coop-advisor.zip` in the Skills section of claude.ai settings.
2. Add the deployment's `/mcp` URL as a custom connector, with no authentication.
3. Start a chat and type `help`.

Custom connectors aren't available on every plan. This path is documented but was **not tested** in this pilot.

### For the deploying team

`worker/wrangler.jsonc` contains no account details and uses a placeholder D1 id.

```sh
cd worker
npx wrangler d1 create jobs-mcp-pilot-slice                # put the returned id in wrangler.jsonc
npx wrangler d1 execute DB --remote --file ../slice/seed.sql
npx wrangler deploy
curl https://<worker>.<subdomain>.workers.dev/health
```

`env.preview` (`wrangler deploy --env preview`) is an optional personal test copy on a deployer's own Free account, with its own D1 database. Bindings are repeated there because Wrangler environments don't inherit them. Everything stays on Workers Free and D1 Free: about 25 rows read per search, 1 per lookup, no paid services.

## c. Tests, Inspector and coverage check

```sh
cd worker
npm test            # vitest: the build-plan release gate (18 tests) + request guard and health (12)
npm run typecheck
npm run inspect     # with `npm run dev` running: MCP Inspector CLI → docs/pilot/inspector-log.md
cd ..
node scripts/check_live_coverage.ts   # → docs/pilot/live-coverage.md (calls the live endpoint 26 times)
```

| Release-gate check (build plan step 3) | Test in `worker/test/release-gate.test.ts` |
| --- | --- |
| Lab type present | `1. lab type present` |
| Shared domain doesn't merge organizations | `2. a shared domain does not merge organizations` (real MIT labs + a same-URL fixture) |
| Parent route labeled | `3. parent and shared routes are labeled` |
| Missing vs empty differ | `4. missing and empty coverage differ` (complete zero, incomplete zero, unavailable, field statuses) |
| Unknown/private args rejected | `5. unknown and private arguments are rejected` |
| Args never logged | `6. arguments are never logged` (fails if any argument value reaches a log line) |
| Mismatched cursor rejected | `7. mismatched cursors are rejected` (other query, other snapshot, malformed) |
| Exact source and checked dates returned | `8. exact sources and checked dates are returned` |
