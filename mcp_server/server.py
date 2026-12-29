"""MCP server exposing the two CampusGuide tools over stdio."""
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp.server.fastmcp import FastMCP

import config
import eligibility
import rag

log = config.setup_logging().getChild("server")
mcp = FastMCP("campusguide")


@mcp.tool()
def search_college_policy(query: str) -> dict:
    """Search uploaded college documents (attendance, hostel, exams, placement rules).
    query must be a complete standalone question."""
    log.info("search: %s", query)
    return {"passages": rag.search(rag.get_collection(), query)}


@mcp.tool()
def check_placement_eligibility(cgpa: Optional[float] = None,
                                active_backlogs: Optional[int] = None,
                                attendance_percent: Optional[float] = None) -> dict:
    """Check whether THIS student is eligible for placements.
    Pass only values the student actually stated. Omit unknown ones; never guess."""
    log.info("eligibility check called")
    return eligibility.check(cgpa, active_backlogs, attendance_percent)


if __name__ == "__main__":
    mcp.run()
