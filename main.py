
from database import (
    create_tables,
    save_project,
    get_project,
    get_all_projects,
    save_review
)

from code_parser import read_source_code

from agent.workflow import app


# ADD PROJECT REQUIREMENTS

def add_project_requirements():

    print("\n========== ADD PROJECT REQUIREMENTS ==========")

    title = input(
        "Enter project title: "
    ).strip()


    if not title:

        print("Project title cannot be empty.")

        return


    print("\nEnter programming requirements.")

    print("Type END on a new line when finished.\n")


    lines = []


    while True:

        line = input()

        if line.strip().upper() == "END":

            break

        lines.append(line)


    requirements = "\n".join(lines).strip()


    if not requirements:

        print("Requirements cannot be empty.")

        return


    project_id = save_project(
        title,
        requirements
    )


    print(
        f"\nRequirements saved successfully. Project ID: {project_id}"
    )


# REVIEW SOURCE CODE

def review_code():

    print("\n========== AVAILABLE PROJECTS ==========")


    projects = get_all_projects()


    if not projects:

        print("No projects found. Add requirements first.")

        return


    # DISPLAY PROJECTS

    for project in projects:

        print(
            f"ID: {project[0]} | Title: {project[1]}"
        )


    try:

        project_id = int(
            input("\nEnter Project ID: ")
        )

    except ValueError:

        print("Please enter a valid numeric project ID.")

        return


    # GET PROJECT DETAILS

    project = get_project(project_id)


    if project is None:

        print("Project not found.")

        return


    project_title = project[1]

    requirements = project[2]


    print("\nProject retrieved:", project_title)


    # GET SOURCE CODE PATH

    file_path = input(
        "Enter source code file path: "
    ).strip().strip('"')


    try:

        code, language, file_name = read_source_code(
            file_path
        )

    except (FileNotFoundError, ValueError, OSError) as error:

        print("Unable to read code:", error)

        return


    # INITIAL STATE

    initial_state = {

        "project_title": project_title,

        "requirements": requirements,

        "code": code,

        "language": language

    }


    print("\n========== STARTING AI CODE REVIEW ==========")


    # EXECUTE LANGGRAPH

    try:

        result = app.invoke(initial_state)

    except Exception as error:

        print("\nCode review could not be completed.")

        print("Error:", error)

        print(
            "Check your GROQ_API_KEY, internet connection "
            "and model availability."
        )

        return


    # GET RESULTS

    quality = result["code_quality"]

    coverage = result["requirement_coverage"]

    bugs = result["bug_analysis"]


    # DISPLAY REPORT

    print("\n=============== CODE REVIEW REPORT ===============")


    print("Project:", project_title)

    print("File:", file_name)

    print("Language:", language)


    # CODE QUALITY

    print("\n--- CODE QUALITY ---")

    print(
        "Quality Score:",
        quality["quality_score"],
        "/ 100"
    )

    print("Summary:", quality["summary"])


    print("\nStrengths:")

    for item in quality["strengths"]:

        print(" -", item)


    print("\nQuality Issues:")

    for item in quality["issues"]:

        print(" -", item)


    # REQUIREMENT COVERAGE

    print("\n--- REQUIREMENT COVERAGE ---")

    print(
        "Coverage Score:",
        coverage["coverage_score"],
        "%"
    )

    print("Summary:", coverage["summary"])


    print("\nCovered Requirements:")

    for item in coverage["covered_requirements"]:

        print(" -", item)


    print("\nPartially Covered Requirements:")

    for item in coverage["partially_covered_requirements"]:

        print(" -", item)


    print("\nMissing Requirements:")

    for item in coverage["missing_requirements"]:

        print(" -", item)


    # BUG ANALYSIS

    print("\n--- BUG AND SECURITY ANALYSIS ---")

    print(
        "Highest Severity:",
        bugs["highest_severity"]
    )


    print("\nPotential Bugs:")

    for item in bugs["bugs"]:

        print(" -", item)


    print("\nSecurity Concerns:")

    for item in bugs["security_concerns"]:

        print(" -", item)


    print("Summary:", bugs["summary"])


    # FINAL DECISION

    print("\n--- FINAL DECISION ---")

    print("Decision:", result["decision"])

    print("Recommendation:", result["recommendation"])


    # SAVE REPORT

    review_id = save_review(
        project_id,
        file_name,
        language,
        code,
        result
    )


    print(
        f"\nReview saved successfully. Review ID: {review_id}"
    )


# MAIN FUNCTION

def main():

    create_tables()


    while True:

        print("\n========== AI CODE REVIEW AGENT ==========")

        print("1. Add project requirements")

        print("2. Review source code")

        print("3. Exit")


        choice = input(
            "Choose an option: "
        ).strip()


        if choice == "1":

            add_project_requirements()


        elif choice == "2":

            review_code()


        elif choice == "3":

            print(
                "Thank you for using AI Code Review Agent."
            )

            break


        else:

            print(
                "Invalid choice. Please select 1, 2, or 3."
            )


if __name__ == "__main__":

    main()
