# Observed issues outside the current correction

## Powerlifting public avatar URLs — 2026-09-15

During the genuine browser check of `https://dev.nolift.training/profiles`,
public avatar requests contained a duplicated `/api/videos/media/` prefix and
returned HTTP 401 at 320, 375 and 1440 pixel widths. The Search page itself
loaded. Gateway: `758baac…`; frontend: `7c77cf5…`. Sanitized response evidence is
in `/tmp/entry-mobile-live-browser.json`. Investigate URL construction and the
existing authorized media contract; preserve permission enforcement.

## Powerlifting ranking percentile request — 2026-09-15

The authenticated Sessions browser sweep observed one HTTP 404 from
`GET /api/stats/ranking_percentile`. Sessions content loaded. The same live
artifact records the response. This was not diagnosed or changed during the
login, landing, banner and small-screen correction.

## 2026-10-06 — powerlifting-app-backend CrashLoopBackOff

`if-portals/powerlifting-app-backend` has been crash-looping for ~8 days (511
restarts). Last log: `"error":{"code":"OAUTH_RESPONSE_IS_NOT_CONFORM"},"msg":"API
startup failed"` — OIDC discovery against Authentik returns a non-conforming
response at startup. The frontend calls relative `/api`, so the live API is
likely down. Not diagnosed further.

## 2026-10-06 — profile search does a table scan per result

`services/profile_views.search` scans `if-user` once, then calls
`visible_profile` → `current_context` → `person_record(mapped_pk)` for every
candidate. When an Athlete's mapped pk (e.g. `operator`) is not itself an
`if-user` key, `person_record` falls back to a full `scan` with a
`mapped_pk` filter — one extra full scan per profile per search request.
Pass the already-loaded owner record instead of re-resolving it.

## 2026-10-11 — powerlifting frontend whole-store subscriptions

~30 components still call `useProgramStore()` without a selector (e.g.
`pages/CalendarPage.tsx`, `pages/Dashboard.tsx`, the chart components), so any
`program` update re-renders them. The Session editor path was fixed; these were
left alone.

## 2026-10-14 — powerlifting tests send live DynamoDB queries

`services/tests/test_relationships.py` (`test_athlete_approval_authorizes_incoming_scope_and_ties`,
`test_approval_requires_explicit_replacement_for_an_active_role_slot`,
`test_changed_competition_date_replaces_inactive_slot_with_observed_revision`)
reach `relationships._legacy_grants`, which queries the real table because
`_table` isn't patched. `services/tests/conftest.py` now blocks live AWS HTTP
calls, so these fail until they patch `_legacy_grants`/`_table`.

## 2026-10-15 — generated rewrite inventories need regeneration

The powerlifting Fission source paths in `docs/contracts/function-inventory.json`,
`function-replacements.json`, and `operation-callers.json` are generated
artifacts. Their former generator was removed with the retired Fission build
scripts; regenerate these inventories with a replacement generator before the
next contract review.
