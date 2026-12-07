# Project Context: Beep Engineering Hiring Task

## Overview
Fix 3 failing tests in the Python job feed repo without modifying the tests, implement the `search` function, and build/deploy the Backend or Frontend track.

## File Structure
- `data/jobs.json`: Contains 325 fictional job posts.
- `jobfeed/__init__.py`: Package init.
- `jobfeed/feed.py`: Core logic, data loading, and search functions to be fixed/extended.
- `tests/test_feed.py`: Test suite (DO NOT MODIFY).
- `ISSUE.md`: Details of the bugs/issues.
- `NOTES.md`: Summary of what broke, what changed, and what was thrown away.

## Task Checklist & Status
- [x] Step 1: Read `ISSUE.md` and run `pytest -q` to identify failing tests. (3 failing: `test_city_aliases_ignore_case`, `test_min_years_takes_the_lowest_number`, `test_dedupe_ignores_case_and_tracking_params`)
- [x] Step 2: Fix `jobfeed/feed.py` so all tests pass without touching `tests/test_feed.py`.
- [x] Step 3: Implement `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py`.
- [x] Step 4: (Backend Track) Add FastAPI/Flask endpoint `GET /jobs?city=Pune&q=analyst` — done in `jobfeed/api.py` (FastAPI, verified with TestClient + live uvicorn/curl).
- [x] Step 5: Write `NOTES.md` (max 10 lines).
- [x] Step 6: Verify all tests pass (`pytest -q`) — 3 passed, 0 failed.
- [ ] Step 7: Push to public GitHub repo. — blocked: folder is not a git repo and pushing needs your remote/credentials.

## Bugs Discovered (notes)
- `min_years` took `nums[-1]` (the largest bound), so "0-2 yrs" -> 2 and fresher posts were filtered out; now `min(nums)`.
- `normalize_city` only matched aliases against the exact-case string, so "Bangalore"/"PUNE" fell through to `.title()`; now aliases on `.lower()`.
- `dedupe` used a case-sensitive `(company, title, city)` key; now casefolded + alias-normalized (URL is not in the key, so tracking params are ignored for free).
- New `search()` is intentionally pure filter + sort (no dedupe; cleaning stays in `dedupe()`/`fresher_feed()`).

## Agent Instructions
- Read this `context.md` before starting work.
- Update the checklist status `[x]` as you complete each step.
- Document any specific bugs discovered in the notes section below.