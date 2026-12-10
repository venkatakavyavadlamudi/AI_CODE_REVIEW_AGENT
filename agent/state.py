from typing import TypedDict, Dict, Any


class State(TypedDict, total=False):

    project_title: str

    requirements: str

    code: str

    language: str

    code_quality: Dict[str, Any]

    requirement_coverage: Dict[str, Any]

    bug_analysis: Dict[str, Any]

    decision: str

    recommendation: str