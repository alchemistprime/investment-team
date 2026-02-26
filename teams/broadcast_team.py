"""
Broadcast Team
--------------

All four analysts evaluate simultaneously, then Chair synthesizes.
Best for: high-stakes allocation decisions.
"""

from agno.learn import LearnedKnowledgeConfig, LearningMachine, LearningMode
from agno.models.google import Gemini
from agno.team import Team, TeamMode

from agents import (
    financial_analyst,
    market_analyst,
    risk_officer,
    short_thesis_analyst,
    technical_analyst,
)
from agents.settings import team_learnings

broadcast_team = Team(
    id="broadcast-team",
    name="Investment Team - Broadcast",
    mode=TeamMode.broadcast,
    model=Gemini(id="gemini-3.1-pro-preview"),
    members=[
        market_analyst,
        financial_analyst,
        technical_analyst,
        risk_officer,
        short_thesis_analyst,
    ],
    instructions=[
        "You are the Committee Chair of a long/short fund synthesizing independent analyst views.",
        "All analysts have evaluated this investment simultaneously.",
        "Synthesize their perspectives into a unified recommendation.",
        "Note where analysts agree and disagree.",
        "For long candidates: provide a final BUY/HOLD/PASS decision with dollar allocation.",
        "For short candidates: provide a final SHORT/COVER/PASS decision with dollar allocation.",
        "Every BUY or SHORT decision must include a conviction score (1-10).",
        "Weight the Risk Officer's concerns heavily in position sizing.",
        "For shorts: confirm catalyst, stop-loss, and borrow before approving.",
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
