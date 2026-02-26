"""
Short Research Workflow
----------------------

Deterministic 7-step pipeline for short candidate evaluation:
Short Thesis Screen → Market Context → Financial+Technical (parallel) → Risk → Memo → Chair.
Best for: standardized, auditable short thesis reviews.
"""

from agno.workflow import Parallel, Step, Workflow

from agents import (
    committee_chair,
    financial_analyst,
    market_analyst,
    memo_writer,
    risk_officer,
    short_thesis_analyst,
    technical_analyst,
)

short_research_workflow = Workflow(
    id="short-research-workflow",
    name="Short Research Pipeline",
    steps=[
        Step(name="Short Thesis Screen", agent=short_thesis_analyst),
        Step(name="Market Context", agent=market_analyst),
        Parallel(
            Step(name="Financial Deep Dive", agent=financial_analyst),  # type: ignore[arg-type]
            Step(name="Technical Analysis", agent=technical_analyst),  # type: ignore[arg-type]
            name="Deep Dive",
        ),
        Step(name="Risk Assessment", agent=risk_officer),
        Step(name="Investment Memo", agent=memo_writer),
        Step(name="Committee Decision", agent=committee_chair),
    ],
)
