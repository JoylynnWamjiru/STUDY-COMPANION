# STUDY-COMPANION

My software-engineering learning journey, one project per phase. Each project
in this repo is something I built while working through a 5-phase roadmap —
the code here is the study log itself.

## The roadmap

| Phase | Theme | What I build | What I read |
|-------|-------|--------------|-------------|
| 1 | Foundations you can trust | Small Python CLI tools | The Pragmatic Programmer |
| 2 | A real backend service | FastAPI + SQLite | The Pragmatic Programmer (testing) |
| 3 | Data that scales | PostgreSQL, modeling, caching | Designing Data-Intensive Applications |
| 4 | Split into services | Services + gateway + queue | Building Microservices |
| 5 | Ship to the cloud | Docker, deploy, CI/CD | Building Microservices + DDIA |

## Projects

### build-log (Phase 1) — daily practice tracker

A command-line tool (Python standard library only) that logs one practice
session per day and tracks my streak. My daily entries live in
`build-log/data/entries.json` and are committed to this repo on purpose, so
the log becomes part of the project's version history.

**Run it** (from the `build-log/` folder):

```
python run.py roadmap    # print the 5-phase roadmap
python run.py log        # record today's session (minutes, phase, what I built...)
python run.py streak     # current streak and longest streak
python run.py history    # past sessions, newest first
```

**Run the tests:**

```
python -m pytest
```

**How it's organized:**

```
build-log/
├── run.py               entry point
├── build_log/
│   ├── cli.py           argument parsing + the four subcommands
│   ├── storage.py       everything that touches entries.json
│   ├── streak.py        pure streak math (no I/O, fully unit-tested)
│   └── roadmap.py       the phase data
├── data/entries.json    my daily log, keyed by date "YYYY-MM-DD"
└── tests/
```

Design rule I'm practicing: **group code by what it depends on.** Only
`storage.py` knows entries live in a JSON file; only `cli.py` prints or
prompts; `streak.py` is pure functions on plain data, which is what makes
it easy to test.

## Status

- [x] Step 1 — repo setup, CLI skeleton, `roadmap` command
- [ ] Step 2 — `storage.py` + the `log` command
- [ ] Step 3 — `streak` + `history` (I implement `compute_streak` myself)
- [ ] Step 4 — pytest suite for the streak logic
