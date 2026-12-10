
import json
import re

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from agent.state import State


load_dotenv()


# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# Helper function to get JSON response

def get_json(prompt, values):
    response = (prompt | llm).invoke(values)

    content = response.content

    # Handle different response formats
    if isinstance(content, list):
        content = "".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in content
        )

    content = str(content).strip()

    # Remove Markdown JSON code fences
    content = re.sub(r"^```(?:json)?\s*", "", content)
    content = re.sub(r"\s*```$", "", content)

    # Extract JSON object
    start = content.find("{")
    end = content.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(
            f"No JSON object found in AI response: {content}"
        )

    json_text = content[start:end + 1]

    try:
        return json.loads(json_text)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Invalid JSON response: {e}\nAI Response: {content}"
        )


# NODE 1: CODE QUALITY ANALYSIS

def analyze_code_quality(state: State):

    print("\n[1/3] Analyzing code quality...")

    prompt = ChatPromptTemplate.from_template(
        """
        You are an experienced software code reviewer.

        Analyze the submitted code for:

        1. Readability
        2. Variable naming
        3. Code structure
        4. Maintainability
        5. Code duplication
        6. Error handling
        7. Programming best practices

        Do not execute the code.
        Do not invent problems.
        Be fair to beginner-level code.

        Return ONLY valid JSON:

        {{
            "quality_score": 0,
            "strengths": [],
            "issues": [],
            "summary": ""
        }}

        Quality score must be between 0 and 100.

        Language:
        {language}

        Source Code:
        {code}
        """
    )

    result = get_json(
        prompt,
        {
            "language": state["language"],
            "code": state["code"]
        }
    )

    result.setdefault("quality_score", 0)
    result.setdefault("strengths", [])
    result.setdefault("issues", [])
    result.setdefault("summary", "")

    result["quality_score"] = max(
        0,
        min(100, int(result["quality_score"]))
    )

    print("Quality Score:", result["quality_score"])

    return {
        "code_quality": result
    }


# NODE 2: REQUIREMENT COVERAGE ANALYSIS

def check_requirement_coverage(state: State):

    print("\n[2/3] Checking requirement coverage...")

    prompt = ChatPromptTemplate.from_template(
        """
        You are a software requirement verification assistant.

        Compare the submitted source code with the
        programming requirements.

        Identify:

        1. Fully covered requirements.
        2. Partially covered requirements.
        3. Missing requirements.

        Only count functionality visible in the submitted code.
        Do not assume that missing files exist.
        Do not execute the code.

        Return ONLY valid JSON:

        {{
            "coverage_score": 0,
            "covered_requirements": [],
            "partially_covered_requirements": [],
            "missing_requirements": [],
            "summary": ""
        }}

        Coverage score must be between 0 and 100.

        Requirements:
        {requirements}

        Programming Language:
        {language}

        Source Code:
        {code}
        """
    )

    result = get_json(
        prompt,
        {
            "requirements": state["requirements"],
            "language": state["language"],
            "code": state["code"]
        }
    )

    result.setdefault("coverage_score", 0)
    result.setdefault("covered_requirements", [])
    result.setdefault("partially_covered_requirements", [])
    result.setdefault("missing_requirements", [])
    result.setdefault("summary", "")

    result["coverage_score"] = max(
        0,
        min(100, int(result["coverage_score"]))
    )

    print("Requirement Coverage:", result["coverage_score"], "%")

    return {
        "requirement_coverage": result
    }


# NODE 3: BUG AND SECURITY ANALYSIS

def identify_code_issues(state: State):

    print("\n[3/3] Identifying bugs and potential issues...")

    prompt = ChatPromptTemplate.from_template(
        """
        You are a careful static code review assistant.

        Analyze the submitted code for:

        1. Logical errors
        2. Edge cases
        3. Input validation problems
        4. Unsafe coding practices
        5. Potential security concerns

        Do not execute the code.
        IMPORTANT:
        Return ONLY one valid JSON object.
        Do not include Markdown formatting.
        Do not include explanations outside JSON.
        Use double quotes for all JSON keys and string values.
        Do not use trailing commas.

        Report only issues supported by the source code.
        If an issue is uncertain, clearly mention that.

        Return ONLY valid JSON:

        {{
            "bugs": [],
            "security_concerns": [],
            "highest_severity": "none",
            "summary": ""
        }}

        Severity must be one of:

        none, low, medium, high, critical

        Language:
        {language}

        Source Code:
        {code}
        """
    )

    result = get_json(
        prompt,
        {
            "language": state["language"],
            "code": state["code"]
        }
    )

    result.setdefault("bugs", [])
    result.setdefault("security_concerns", [])
    result.setdefault("highest_severity", "medium")
    result.setdefault("summary", "")

    allowed = [
        "none",
        "low",
        "medium",
        "high",
        "critical"
    ]

    severity = str(
        result["highest_severity"]
    ).lower().strip()

    if severity not in allowed:
        severity = "medium"

    result["highest_severity"] = severity

    print("Highest Severity:", severity)

    return {
        "bug_analysis": result
    }


# FINAL NODE 1: APPROVED

def approved(state: State):

    print("\nCode Review: APPROVED")

    return {
        "decision": "APPROVED",

        "recommendation": (
            "The submitted code appears to satisfy the "
            "requirements and no major issues were identified. "
            "Run tests and obtain human approval before merging."
        )
    }


# FINAL NODE 2: NEEDS REVIEW

def needs_review(state: State):

    print("\nCode Review: NEEDS REVIEW")

    return {
        "decision": "NEEDS REVIEW",

        "recommendation": (
            "Some requirements or code quality concerns need "
            "manual verification before approval."
        )
    }


# FINAL NODE 3: REWORK

def rework(state: State):

    print("\nCode Review: REWORK")

    return {
        "decision": "REWORK",

        "recommendation": (
            "Major requirements appear to be missing or "
            "significant issues were identified. "
            "Modify the code and submit it again."
        )
    }
