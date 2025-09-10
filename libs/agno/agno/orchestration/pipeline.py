"""Minimal orchestration pipeline using Agno agents and team.

This module defines simple agents for an Idea -> Plan -> Arch -> Dev -> Review -> Integrate
pipeline. Each agent echoes deterministic output so tests can verify sequencing without
requiring network or real LLM calls.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from agno.agent.agent import Agent
from agno.models.base import Model
from agno.team.team import Team


# -------------------- Dataclasses for stage payloads --------------------


@dataclass
class IdeaInput:
    idea: str


@dataclass
class IdeaBrief:
    summary: str


@dataclass
class PlanSpec:
    plan: str


@dataclass
class ArchSpec:
    architecture: str


@dataclass
class DevPatch:
    diff: str


@dataclass
class ReviewReport:
    ok: bool


@dataclass
class IntegrationResult:
    merged: bool


# -------------------- Mock model --------------------


class MockLLMProvider(Model):
    """Deterministic LLM provider used for tests."""

    def invoke(self, prompt: str) -> str:  # type: ignore[override]
        # produce deterministic output based on prompt
        return f"mock:{prompt}"


# -------------------- Agents --------------------


class IdeaAgent(Agent):
    def __init__(self) -> None:
        super().__init__(model=MockLLMProvider())

    def _run(self, input: IdeaInput) -> IdeaBrief:  # type: ignore[override]
        summary = self.model.invoke(input.idea)
        return IdeaBrief(summary=summary)


class PlannerAgent(Agent):
    def __init__(self) -> None:
        super().__init__(model=MockLLMProvider())

    def _run(self, input: IdeaBrief) -> PlanSpec:  # type: ignore[override]
        plan = self.model.invoke(input.summary)
        return PlanSpec(plan=plan)


class ArchitectAgent(Agent):
    def __init__(self) -> None:
        super().__init__(model=MockLLMProvider())

    def _run(self, input: PlanSpec) -> ArchSpec:  # type: ignore[override]
        arch = self.model.invoke(input.plan)
        return ArchSpec(architecture=arch)


class DevAgent(Agent):
    def __init__(self) -> None:
        super().__init__(model=MockLLMProvider())

    def _run(self, input: ArchSpec) -> DevPatch:  # type: ignore[override]
        diff = self.model.invoke(input.architecture)
        return DevPatch(diff=diff)


class ReviewAgent(Agent):
    def __init__(self) -> None:
        super().__init__(model=MockLLMProvider())

    def _run(self, input: DevPatch) -> ReviewReport:  # type: ignore[override]
        review = self.model.invoke(input.diff)
        ok = "fail" not in review
        return ReviewReport(ok=ok)


class IntegratorAgent(Agent):
    def __init__(self) -> None:
        super().__init__(model=MockLLMProvider())

    def _run(self, input: ReviewReport) -> IntegrationResult:  # type: ignore[override]
        merged = input.ok
        return IntegrationResult(merged=merged)


# -------------------- Team orchestrator --------------------


def build_pipeline() -> Team:
    """Create a Team that runs all agents sequentially."""
    members: List[Agent] = [
        IdeaAgent(),
        PlannerAgent(),
        ArchitectAgent(),
        DevAgent(),
        ReviewAgent(),
        IntegratorAgent(),
    ]
    return Team(members=members, delegate_task_to_all_members=True, determine_input_for_members=True)


__all__ = [
    "IdeaInput",
    "IdeaBrief",
    "PlanSpec",
    "ArchSpec",
    "DevPatch",
    "ReviewReport",
    "IntegrationResult",
    "build_pipeline",
]
