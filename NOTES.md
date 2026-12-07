# NOTES

1. **Bugs:** City alias matching and duplicate detection were case-sensitive; experience parsing did not select the minimum accepted years correctly.
2. **Fixes:** Used `casefold()` for case-insensitive matching and `min()` to extract the minimum experience value.
3. Updated duplicate detection using normalized company, title, and city values.
4. Added `search()` with optional city, role keyword, and fresher-only filtering (default: `True`).
5. Added a modular FastAPI backend with `GET /jobs`, supporting `city`, `q`, and `fresher_only` query parameters.
6. Separated API routes into `api/routes.py`; kept `main.py` limited to app initialization and router registration.
7. Sorted API results by `posted_on` in descending order (newest first).
8. Kept existing function signatures and tests unchanged; all 3 provided tests pass.
9. **Discarded:** URL-based deduplication, as duplicate identity is determined by company, title, and city.