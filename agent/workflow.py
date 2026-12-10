
from langgraph.graph import StateGraph, START, END

from agent.state import State

from agent.nodes import (
    analyze_code_quality,
    check_requirement_coverage,
    identify_code_issues,
    approved,
    needs_review,
    rework
)


# CONDITIONAL ROUTING FUNCTION

def route_review(state: State):

    coverage = state["requirement_coverage"]["coverage_score"]

    quality = state["code_quality"]["quality_score"]

    severity = state["bug_analysis"]["highest_severity"]


    # Condition 1: Rework

    if severity in ["critical", "high"] or coverage < 50:

        return "rework"


    # Condition 2: Approved

    if (
        coverage >= 85
        and quality >= 80
        and severity in ["none", "low"]
    ):

        return "approved"


    # Condition 3: Needs Review

    return "needs_review"


# CREATE STATE GRAPH

graph = StateGraph(State)


# REGISTER ANALYSIS NODES

graph.add_node(
    "analyze_code_quality",
    analyze_code_quality
)

graph.add_node(
    "check_requirement_coverage",
    check_requirement_coverage
)

graph.add_node(
    "identify_code_issues",
    identify_code_issues
)


# REGISTER FINAL DECISION NODES

graph.add_node("approved", approved)

graph.add_node("needs_review", needs_review)

graph.add_node("rework", rework)


# CONNECT NODES

graph.add_edge(
    START,
    "analyze_code_quality"
)

graph.add_edge(
    "analyze_code_quality",
    "check_requirement_coverage"
)

graph.add_edge(
    "check_requirement_coverage",
    "identify_code_issues"
)


# CONDITIONAL EDGES

graph.add_conditional_edges(
    "identify_code_issues",
    route_review,
    {
        "approved": "approved",
        "needs_review": "needs_review",
        "rework": "rework"
    }
)


# CONNECT FINAL NODES TO END

graph.add_edge("approved", END)

graph.add_edge("needs_review", END)

graph.add_edge("rework", END)


# COMPILE WORKFLOW

app = graph.compile()
