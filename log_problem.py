import os
import sys
import json


def get_quoted_input(prompt_text):
    print(f"\n--- {prompt_text} ---")
    print(
        "Instructions: Wrap your input in matching 'single' or \"double\" quotes."
    )
    print("              You can press Enter for new lines inside the quotes.")

    lines = []
    started_with_quote = None

    while True:
        try:
            line = input("> " if not lines else "... ")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting logger.")
            sys.exit(0)

        if not lines:
            stripped = line.strip()
            if not stripped:
                print("Error: Input cannot be empty. Please start with a quote.")
                continue

            if stripped.startswith('"'):
                started_with_quote = '"'
            elif stripped.startswith("'"):
                started_with_quote = "'"
            else:
                print("Error: Input MUST start with a single (') or double (\") quote.")
                continue

        lines.append(line)
        current_text = "\n".join(lines).strip()

        if len(current_text) > 1 and current_text.endswith(started_with_quote):
            return current_text[1:-1].strip()


def get_simple_input(prompt_text):
    while True:
        try:
            val = input(f"\n{prompt_text}: ").strip()
            if val:
                return val
            print("This field cannot be blank.")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting logger.")
            sys.exit(0)


def get_bool_input(prompt_text):
    while True:
        try:
            val = input(f"\n{prompt_text} (y/n): ").strip().lower()
            if val in ("y", "yes"):
                return True
            elif val in ("n", "no"):
                return False
            print("Please enter y or n.")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting logger.")
            sys.exit(0)


def log_problem(save_path):
    print("\n====================================")
    print("    MATH PROBLEM DATABASE LOGGER    ")
    print("====================================")

    category      = get_simple_input("Category (Field of math)")
    problem_type  = get_simple_input("Type of Problem (Exercise, Theorem, Computation, etc)")
    source        = get_simple_input("Problem Source")
    problem       = get_quoted_input("Problem Statement (LaTeX recommended)")
    what_i_knew   = get_quoted_input("What I knew")
    first_attempt = get_quoted_input("First attempt")
    first_try     = get_bool_input("Solved on first try?")

    stuck_on = None
    if not first_try:
        stuck_on = get_quoted_input("Stuck on")

    insight = get_quoted_input("Insight")

    problem_data = {
        "Category": category,
        "Problem Source": source,
        "Problem": problem,
        "Problem Type": problem_type,
        "What I knew": what_i_knew,
        "First attempt": first_attempt,
        "First try": first_try,
        "Insight": insight,
    }

    if stuck_on is not None:
        problem_data["Stuck on"] = stuck_on

    existing_data = []
    if os.path.exists(save_path):
        try:
            with open(save_path, "r") as f:
                content = json.load(f)
                if isinstance(content, list):
                    existing_data = content
        except Exception as e:
            print(f"\n[Error] Failed to read existing database: {e}")
            return

    existing_data.append(problem_data)

    try:
        with open(save_path, "w") as f:
            json.dump(existing_data, f, indent=2, ensure_ascii=False)
        print(f"\n[Success] Problem saved to: {save_path}")
    except Exception as e:
        print(f"\n[Error] Failed to write to file: {e}")


def main():
    save_path = "~/learning_log/math_problems_db.json"

    while True:
        log_problem(save_path)
        if not get_bool_input("\nLog another problem?"):
            print("\nExiting logger.")
            break


if __name__ == "__main__":
    main()