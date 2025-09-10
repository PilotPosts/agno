# PR-0 Orchestration Report

## Repo Recon Report

- **Agent** (`libs/agno/agno/agent/agent.py`): Core single-agent abstraction with built-in memory, session, and tool integration. Each pipeline stage (Idea, Planner, Architect, Reviewer, Integrator) will subclass this.
- **Team** (`libs/agno/agno/team/team.py`): Multi-agent coordination. Using `delegate_task_to_all_members` and `determine_input_for_members=True` enables sequential hand-offs between stages.
- **Workflow** (`libs/agno/agno/workflow/workflow.py`): Provides step objects, branching, and event hooks. We will initially rely on `Team` and migrate to `Workflow` if we need richer rollback or CI callbacks.
- **MemoryManager** (`libs/agno/agno/memory/manager.py`): Persists stage outputs and commit references for rollback.
- **Model** base (`libs/agno/agno/models/base.py`): Base interface for LLM providers. A deterministic `MockLLMProvider` will extend this.
- **Toolkit** (`libs/agno/agno/tools/toolkit.py`): Pattern for bundling external service integrations. Deterministic mock services (maps, payments, SMS, etc.) will reuse this.
- **Testing patterns** (`libs/agno/tests/unit/team/test_basic.py`): Demonstrates pytest style and team delegation tests; serves as template for our unit tests.

## Orchestration Plan

- **Team Mode**: A top-level *Coordinate* `Team` delegates sequentially across agents: Idea → Planner → Architecture → Development → Review → Integration.
- **State Contracts**: Each stage emits a Pydantic model (`IdeaBrief`, `PlanSpec`, `ArchSpec`, `DevPatch`, `ReviewReport`, `IntegrationResult`). The team session carries outputs forward so each agent receives prior context plus shared metadata (locale, seed, fixture paths).
- **Failure Handling**: Agents return `{status: SUCCESS|FAIL, data, error}`. The team halts on `FAIL`. Review failures attach the commit SHA to session memory and skip Integration, allowing rollback to Development.

## Mocking & Testing Strategy

- **Adapters**:
  - `MockLLMProvider` (subclass of `Model`) – deterministic `invoke/ainvoke` based on seed and prompt.
  - `ExternalService` interface with mock implementations (`MockMaps`, `MockPayments`, `MockSMS`, `MockPush`, `MockGeocoder`, `MockAuth`, `MockFleet`). These will be registered via `Toolkit` for easy injection.
- **Fixtures & Seeds**: JSON fixtures under `mocks/fixtures/` will describe merchants, items, and coordinates for Bnei Brak, Bet Shemesh, Jerusalem, and Tel Aviv. Locale defaults: `Asia/Jerusalem`, currency `ILS`, phone `+972`. A seed in the workflow context ensures deterministic outputs.
- **Testing**:
  - *Unit*: Each agent and mock adapter will have dedicated pytest modules using the mock providers.
  - *E2E*: Full Idea → Integration scenario: "Customer places food order in Bnei Brak; merchant confirms; courier delivers" using only mocks.
  - *Coverage*: Target ≥85% using `pytest --cov=.`. CI will run `ruff format`, `ruff check`, `mypy`, and tests without network calls.

## CI Outline

The GitHub Actions workflow will:
1. Install dependencies via `scripts/dev_setup.sh`.
2. Run `ruff format`, `ruff check`, and `mypy` in `libs/agno` and other packages.
3. Execute `pytest --cov` for unit and E2E tests.
4. Fail if any step attempts network access or if coverage <85%.

## Decision Log

- Adopt `Team` for initial orchestration; `Workflow` kept in reserve for advanced branching/rollback.
- All external interactions are mocked to guarantee offline, deterministic CI runs.

