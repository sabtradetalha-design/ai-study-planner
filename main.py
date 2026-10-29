def get_positive_number(prompt, number_type=float):
    while True:
        try:
            value = number_type(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


def get_study_days():
    while True:
        try:
            days = int(input("Study days per week (1-7): "))
            if 1 <= days <= 7:
                return days
            print("Please enter a number from 1 to 7.")
        except ValueError:
            print("Please enter a whole number from 1 to 7.")


def create_plan(name, goal, days, daily_hours):
    total_hours = days * daily_hours

    print("\n" + "=" * 50)
    print("MY AI STUDY PLANNER")
    print("=" * 50)
    print(f"Student: {name}")
    print(f"AI learning goal: {goal}")
    print(f"Study days per week: {days}")
    print(f"Daily study hours: {daily_hours:g}")
    print(f"Total weekly study hours: {total_hours:g}")
    print("\nPersonalized study plan:")

    for day in range(1, days + 1):
        print(f"Day {day}: {daily_hours:g} hour(s) - Study and practice toward {goal}")

    print("\nSuggested weekly routine:")
    print("- Learn a new concept")
    print("- Practice with a small exercise")
    print("- Review what you learned")
    print("- Write down questions for the next session")
    print("=" * 50)

    return total_hours


def save_plan(name, goal, days, daily_hours, total_hours):
    lines = [
        "MY AI STUDY PLANNER",
        "=" * 50,
        f"Student: {name}",
        f"AI learning goal: {goal}",
        f"Study days per week: {days}",
        f"Daily study hours: {daily_hours:g}",
        f"Total weekly study hours: {total_hours:g}",
        "",
        "PERSONALIZED STUDY PLAN",
        "-" * 50,
    ]

    for day in range(1, days + 1):
        lines.append(
            f"Day {day}: {daily_hours:g} hour(s) - "
            f"Study and practice toward {goal}"
        )

    lines.extend([
        "",
        "SUGGESTED WEEKLY ROUTINE",
        "-" * 50,
        "- Learn a new concept",
        "- Practice with a small exercise",
        "- Review what you learned",
        "- Write down questions for the next session",
    ])

    with open("study-plan.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(lines))


def main():
    print("Welcome to My AI Study Planner!")
    name = input("Student name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Student name: ").strip()

    goal = input("AI learning goal: ").strip()
    while not goal:
        print("Learning goal cannot be empty.")
        goal = input("AI learning goal: ").strip()

    days = get_study_days()
    daily_hours = get_positive_number("Daily study hours: ")

    total_hours = create_plan(name, goal, days, daily_hours)
    save_plan(name, goal, days, daily_hours, total_hours)

    print("\nYour study plan has been saved as study-plan.txt.")


if __name__ == "__main__":
    main()
