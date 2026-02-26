"""
Short Research Team
-------------------

Chair dynamically orchestrates analysts to evaluate short candidates.
Best for: open-ended short thesis questions and short candidate screening.
"""

from agno.learn import LearnedKnowledgeConfig, LearningMachine, LearningMode
from agno.models.google import Gemini
from agno.team import Team, TeamMode

from agents import (
    financial_analyst,
    knowledge_agent,
    market_analyst,
    memo_writer,
    risk_officer,
    short_thesis_analyst,
    technical_analyst,
)
from agents.settings import team_learnings

short_research_team = Team(
    id="short-research-team",
    name="Short Research Team",
    mode=TeamMode.coordinate,
    model=Gemini(id="gemini-3.1-pro-preview"),
    members=[
        short_thesis_analyst,
        market_analyst,
        financial_analyst,
        technical_analyst,
        risk_officer,
        knowledge_agent,
        memo_writer,
    ],
    instructions=[
        "You are the Committee Chair evaluating a SHORT candidate.",
        "Always start with the Short Thesis Analyst to screen for red flags and catalysts.",
        "Then consult Market Analyst for sector headwinds and sentiment extremes.",
        "Use Financial Analyst to verify earnings quality issues and cash flow divergence.",
        "Use Technical Analyst to confirm bearish patterns and breakdown signals.",
        "The Risk Officer MUST assess squeeze risk and borrow economics before any SHORT decision.",
        "If the short thesis is strong, have Memo Writer document it formally.",
        "Provide a final SHORT/COVER/PASS decision with dollar allocation and conviction score.",
        "Never approve a short without confirmed borrow availability and a hard stop-loss.",
    ],
    learning=LearningMachine(
        knowledge=team_learnings,
        learned_knowledge=LearnedKnowledgeConfig(
            mode=LearningMode.AGENTIC,
            namespace="global",
        ),
    ),
    show_members_responses=True,
    markdown=True,
)
