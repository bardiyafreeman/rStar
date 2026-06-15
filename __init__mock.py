"""
Mock R* Framework Module

This module provides a mock implementation of the rstar (R*) framework
for environments where the actual rstar package is not available.

The mock allows iYojana to operate in graceful fallback mode without
generating import errors or warnings.
"""

import asyncio
from typing import Dict, Any, List, Optional


class RStarTree:
    """Mock R* reasoning tree for fallback mode"""

    def __init__(self, llm_client=None, available_tools=None, **kwargs):
        self.llm_client = llm_client
        self.available_tools = available_tools or []
        self.mock_mode = True

    async def find_optimal_plan(self, goal: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Mock optimal plan finding - returns simple fallback plan"""
        return {
            "goal": goal,
            "steps": [
                {
                    "step": 1,
                    "description": f"Analyze goal: {goal}",
                    "tool": "analysis",
                    "status": "pending",
                },
                {
                    "step": 2,
                    "description": f"Execute actions for: {goal}",
                    "tool": "execution",
                    "status": "pending",
                },
            ],
            "fallback_mode": True,
            "mock_rstar": True,
            "timestamp": "mock_timestamp",
        }


# Export the mock classes
__all__ = ["RStarTree"]
