from fastapi import APIRouter, HTTPException
from typing import List
from app.models.challenge import Challenge, Tool
from app.data.challenges_data import challenges
from app.data.tools_data import tools

router = APIRouter()

# ============= CHALLENGES ENDPOINTS =============

@router.get("/challenges", response_model=List[Challenge])
async def get_all_challenges():
    """
    Get all daily challenges
    """
    return challenges

@router.get("/challenges/{challenge_id}", response_model=Challenge)
async def get_challenge_by_id(challenge_id: int):
    """
    Get a specific challenge by ID
    """
    challenge = next((c for c in challenges if c["id"] == challenge_id), None)
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")
    return challenge

@router.get("/challenges/today", response_model=Challenge)
async def get_today_challenge():
    """
    Get today's featured challenge (for now, returns first challenge)
    """
    if not challenges:
        raise HTTPException(status_code=404, detail="No challenges available")
    return challenges[0]

# ============= TOOLS ENDPOINTS =============

@router.get("/tools", response_model=List[Tool])
async def get_all_tools():
    """
    Get all AI tools
    """
    return tools

@router.get("/tools/{tool_id}", response_model=Tool)
async def get_tool_by_id(tool_id: int):
    """
    Get a specific tool by ID
    """
    tool = next((t for t in tools if t["id"] == tool_id), None)
    if not tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return tool

@router.get("/tools/category/{category}", response_model=List[Tool])
async def get_tools_by_category(category: str):
    """
    Get tools filtered by category
    """
    filtered_tools = [t for t in tools if t["category"].lower() == category.lower()]
    return filtered_tools

# ============= STATS ENDPOINT =============

@router.get("/stats")
async def get_stats():
    """
    Get platform statistics
    """
    return {
        "total_challenges": len(challenges),
        "total_tools": len(tools),
        "categories": list(set([t["category"] for t in tools]))
    }