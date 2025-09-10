from agno.orchestration import (
    IdeaInput,
    build_pipeline,
    IntegrationResult,
)


def test_pipeline_runs_sequentially() -> None:
    team = build_pipeline()
    result = team.run(IdeaInput(idea="hello"))
    assert isinstance(result, IntegrationResult)
    assert result.merged is True
