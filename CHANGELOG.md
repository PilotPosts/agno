# Changelog

## PR-0: orchestration design and testing strategy
- Documented repository reconnaissance, orchestration plan, and mocking/testing approach in `docs/orchestration/PR0_REPORT.md`.
- Established offline, deterministic CI strategy with mocked external services.


## PR-1: minimal orchestration skeleton
- Introduced offline pipeline with mock agents and team wiring.
- Added first unit test verifying sequential Idea -> Integration flow.
- Added root helper scripts `bb.sh` (setup) and `bbb.sh` (validation) for easier local usage.
