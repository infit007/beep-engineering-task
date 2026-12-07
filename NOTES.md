# NOTES.md
1. Bug: `min_years` returned the LAST number ("0-2 yrs" -> 2), so 0-2/1-3 posts were rejected and freshers vanished; now returns `min(nums)` (= 0 for "Fresher"/"Internship" as before).
2. Bug: `normalize_city` looked up aliases with the raw string ("Bangalore" missed); now aliases on `.lower()` and falls back to `.title()`, so "PUNE" -> "Pune", "Bangalore" -> "Bengaluru".
3. Bug: `dedupe` key was case-sensitive; company/title now `strip().casefold()` and city is compared through `normalize_city`, so pune/Pune and bangalore/Bengaluru collide; URLs are not in the key, so tracking params are ignored.
4. Added `search(jobs, city=None, role_contains=None, fresher_only=True)`: alias/case-insensitive city match, case-insensitive title substring, fresher filter by default, output cities normalized, sorted `posted_on` newest first; `load()` also falls back to the repo root if the cwd differs.
5. Backend track: `jobfeed/api.py` (FastAPI) exposes `GET /jobs?city=Pune&q=analyst` mapping `q` -> `role_contains`, returning `search()` JSON; verified via TestClient and a live `uvicorn` + curl (200 OK). `requirements.txt` added.
6. Thrown away: nothing deleted; deliberately kept `search()` as pure filter+sort (no dedupe — that stays in `dedupe()`/`fresher_feed()`), and skipped the frontend track (backend track chosen).
7. Open: Step 7 (GitHub push) needs your remote/credentials — this folder is not a git repo yet; `pytest -q` = 3 passed.
