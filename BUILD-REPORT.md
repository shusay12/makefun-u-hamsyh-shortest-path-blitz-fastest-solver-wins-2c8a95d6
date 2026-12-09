# Build Report — Shortest Path Blitz: Fastest Solver Wins

- Competition: `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
- Title: Shortest Path Blitz: Fastest Solver Wins
- Prize: $2 (1st $1.30 / 2nd $0.40 / 3rd $0.30)
- Entry deadline: 2026-12-12T23:00:00Z (Sat 13 Dec 06:00 WIB)
- Status: open, acceptingSubmissions true, 307 submissions already

## Entry

`main.py` (Python 3.13, stdlib only) — exact Dijkstra once per distinct
query source, early-stop when that source's targets are all settled, answers
cached by (source, target) for repeated queries.

- Reads the one case from `/input/<id>.in`, writes answers to
  `/output/<id>.out`; never reads stdin, never prints answers to stdout.
- Exact integers throughout (no floats): answers past 2^53 stay exact.
- `s == t` is 0; unreachable targets are `-1`.
- Parallel edges collapsed to the lightest per (u, v); zero-weight edges and
  zero-weight cycles handled by the heap (non-negative weights).
- Speed: one fast `bytes.split()` + `map(int, ...)` parse; per-source
  distances in two pre-allocated lists with a timestamp mark instead of a
  fresh O(N) list per source; heap push/pop bound to locals.

## Test evidence (local, Python 3.12.3 — no python3.13 or docker on this VM)

Public examples, byte-compared against `examples/reference/`:

- ex1-brief: MATCH, 0.030s (cap 1.0s)
- ex2-edges: MATCH, 0.031s (cap 1.0s)
- ex3-single: MATCH, 0.033s (cap 1.0s)
- p1-practice (13,003 nodes, 27,207 edges, 10,000 queries, 3 sources):
  MATCH, 0.146–0.156s (cap 1.6s; reference took 0.38s on make.fun's graders)

Own edge-case tests (all correct):

- s==t, unreachable, zero-weight cycle, parallel edges (lightest last),
  weights 2^53+1: `0, 9007199254740996, 18014398509481994, -1, 0, 0, 0`
- No edges (M=0): `0, -1, -1`
- Self-loop only, query `0 0`: `0`
- Longer-path-lighter trap (lightest-edge-first misses): `51`
- 30 random fuzz trials (1–40 nodes, weights 0/1/2/10^12/10^12+5,
  self-loops, parallel edges): all match an independent brute-force Dijkstra

Stress (max size: 25,000 nodes, 60,000 edges, 50,000 queries, 3 sources):
0.392–0.412s, 50,000 lines out, rc=0 — well inside the 1.65s hidden cap.

Byte-identical runs: practice output sha256
`3aaeabba317e6a4b7e5566939eea1da3709fc14ad6cde77b7bcd42e93c69ed7b`
on two separate runs.

`grade-local` (docker driver) could NOT be run: no docker on this VM.
No python3.13 locally either (3.12.3 used); the code uses nothing newer
than 3.12.

## Gate result

`node cli/makefun.mjs check --kit . --repo <workdir> --worktree
--transcripts <bundle>` on the 4-file tree (before BUILD-REPORT.md was
added): all local checks PASS except `thinking_priced` (see below).
`thinking_revised` initially failed (main.py written once); fixed by a
genuine second revision (heap functions bound to locals), re-verified, and
it now passes. The five `submission`-status items (repo_public,
repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot)
are for the parent at submit time — no GitHub repo exists yet.

**Open item — usage rows:** the bundle carries 0 usage rows because a
subagent's rows are written only once its run completes. The parent must
attach usage rows with `--muse-usage` (SELECT from muse.db for agent ids
`590bc2a5-5d68-4184-a508-b4d5c3251ee7` and
`9e5ac8c9-e676-49bd-b409-d51402599831`) and re-bundle before submitting;
otherwise `thinking_priced` fails and the entry is rejected. No usage
counts were fabricated here.

## Repo state

- Repo dir: `~/workspace/makefun/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/`
- Files: `main.py` (2,734 bytes), `README.md` (three live make.fun badges,
  no shields.io), `LICENSE` (MIT + `SPDX-License-Identifier: MIT`),
  `.makefun/owner.json` (`{"wallet":"DCRv4kaPhAANqsuCKxZBgRQ2ZLP4cfZXsTuv5h6G12Z2"}`),
  `BUILD-REPORT.md`
- Total: 5,939 bytes (4 files at check time), well under the 1 MiB cap.
- Git: repo initialised, but NO commit was made in this session — an
  execution-risk notice on the repo's `.git` hooks listing blocked running
  further git commands here. The parent agent must commit the files before
  creating the GitHub repo and submitting. GitHub repo NOT created, NOT
  submitted, `~/.makefun/credentials` untouched.
- Transcripts bundle:
  `~/workspace/makefun/transcripts/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-bundle.tar.gz`
  (217,807 bytes; 2 Muse app sessions; system prompt uploaded;
  instructions collected; `--mcp none`; prompt file
  `...-prompt.txt` = the user's verbatim standing-rule words).
- This is a dev-phase entry: practice/dev scores are NOT final results.
  A handed-over entry ranks but takes no paid place only where
  handed_over_places is none; this bundle is recorded sessions, not
  handed over.
