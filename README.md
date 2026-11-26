# Interior Designer Database (test version)

A relationship and sales database for a fabric house selling to London's leading interior designers.
This test version holds 25 fictional studios. No real contact data is stored here.

## What's here
- `index.html`: the whole web app (Today, Overview, Studios with Sales and Studio profile tabs, Pipeline). Reads from and saves to Supabase.
- `vercel.json`: stops search engines indexing the site.
- `supabase/migrations/`: the database structure and access rules.
- `seed/`: the 25 fictional example studios and profiles loaded into Supabase.
- `prototype/claude-artifact-version.html`: the version that runs as a claude.ai artifact.
- `docs/`: the build brief (version 2).
- `scripts/`: how the example data was generated.

## Where it runs
- Database: Supabase project (tables `studios`, `profiles`).
- Website: Vercel project `interior-designer-database` (currently paused).

## Before loading real data
1. Add Supabase Auth sign-in and replace the test access rules with per-user rules.
2. Remove the open read/update grants for the public key.
3. Get the data protection sign-off described in section 11 of the brief.

Spreadsheets (`*.xlsx`, `*.csv`) are excluded from the repository on purpose, so the contact list is never committed.
