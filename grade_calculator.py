# ============================================================
# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Internship Program - Python Fundamentals
# ============================================================

import os
import datetime

# ── ANSI Color codes for terminal output ──────────────────────
class Colors:
    HEADER  = '\033[95m'
    BLUE    = '\033[94m'
    GREEN   = '\033[92m'
    YELLOW  = '\033[93m'
    RED     = '\033[91m'
    CYAN    = '\033[96m'
    BOLD    = '\033[1m'
    RESET   = '\033[0m'

def colored(text, color):
    """Wrap text in ANSI color codes."""
    return f"{color}{text}{Colors.RESET}"


# ── Grade logic ───────────────────────────────────────────────

def calculate_grade(average):
    """
    Return (grade_letter, comment) based on average marks.
    Grade scale:
        A  → 90–100
        B  → 80–89
        C  → 70–79
        D  → 60–69
        F  → below 60
    """
    if average >= 90:
        return 'A', 'Excellent! Outstanding performance – keep it up!'
    elif average >= 80:
        return 'B', 'Very Good! You are performing well.'
    elif average >= 70:
        return 'C', 'Good. A bit more effort will take you further.'
    elif average >= 60:
        return 'D', 'Needs Improvement. Dedicate more time to studies.'
    else:
        return 'F', 'Failed. Please seek guidance from your teacher.'


def grade_color(grade):
    """Return the appropriate color for a grade letter."""
    mapping = {
        'A': Colors.GREEN,
        'B': Colors.CYAN,
        'C': Colors.YELLOW,
        'D': Colors.YELLOW,
        'F': Colors.RED,
    }
    return mapping.get(grade, Colors.RESET)


# ── Input helpers ─────────────────────────────────────────────

def get_valid_number(prompt, min_val=0, max_val=100):
    """
    Keep asking until the user enters a float within [min_val, max_val].
    Handles both ValueError (non-numeric) and range errors.
    """
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(colored(f"  ⚠  Please enter a number between {min_val} and {max_val}.", Colors.YELLOW))
        except ValueError:
            print(colored("  ✗  Invalid input! Please enter a numeric value.", Colors.RED))


def get_valid_int(prompt, min_val=1):
    """Keep asking until the user enters an integer ≥ min_val."""
    while True:
        try:
            value = int(input(prompt))
            if value >= min_val:
                return value
            else:
                print(colored(f"  ⚠  Please enter a whole number ≥ {min_val}.", Colors.YELLOW))
        except ValueError:
            print(colored("  ✗  Invalid input! Please enter a whole number.", Colors.RED))


def get_non_empty_string(prompt):
    """Keep asking until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(colored("  ✗  This field cannot be empty. Please try again.", Colors.RED))


# ── Display helpers ───────────────────────────────────────────

def print_header(title):
    line = "=" * 62
    print(colored(line, Colors.BLUE))
    print(colored(f"{title:^62}", Colors.BOLD))
    print(colored(line, Colors.BLUE))


def print_section(title):
    line = "-" * 62
    print(colored(line, Colors.CYAN))
    print(colored(f"  {title}", Colors.CYAN))
    print(colored(line, Colors.CYAN))


# ── Core features ─────────────────────────────────────────────

def collect_students(num_students, subjects):
    """
    Collect name + subject marks for every student.
    Returns:
        student_names  – list of strings
        student_marks  – list of lists (one inner list per student)
        student_results – list of dicts {average, grade, comment}
    """
    student_names   = []
    student_marks   = []
    student_results = []

    for i in range(num_students):
        print()
        print_section(f"STUDENT {i + 1} of {num_students}")

        name = get_non_empty_string("  Student Name : ")
        student_names.append(name)

        print(f"  Enter marks out of 100 for {colored(name, Colors.BOLD)}:")
        marks = []
        for subject in subjects:
            mark = get_valid_number(f"    {subject:<12}: ")
            marks.append(mark)

        student_marks.append(marks)

        average = sum(marks) / len(marks)
        grade, comment = calculate_grade(average)

        student_results.append({
            'average': average,
            'grade'  : grade,
            'comment': comment,
        })

        # Quick per-student feedback right after entry
        color = grade_color(grade)
        print(colored(f"\n  ✔  Average: {average:.1f}  |  Grade: {grade}  →  {comment}", color))

    return student_names, student_marks, student_results


def display_results(student_names, student_marks, student_results, subjects):
    """Print a formatted results table."""
    print()
    print_header("RESULTS SUMMARY")

    # Table header
    sub_headers = " | ".join(f"{s[:6]:>6}" for s in subjects)
    header = f"{'No.':<4} {'Name':<20} | {sub_headers} | {'Avg':>6} | {'Grade':^5} | Comment"
    print(colored(header, Colors.BOLD))
    print("-" * 90)

    for i, (name, marks, result) in enumerate(zip(student_names, student_marks, student_results), 1):
        sub_values = " | ".join(f"{m:>6.1f}" for m in marks)
        grade  = result['grade']
        avg    = result['average']
        comment = result['comment']
        color  = grade_color(grade)

        row = f"{i:<4} {name:<20} | {sub_values} | {avg:>6.1f} | {colored(f'{grade:^5}', color)} | {comment}"
        print(row)

    print("-" * 90)


def display_statistics(student_names, student_results, subjects, student_marks):
    """Print class-level statistics."""
    averages = [r['average'] for r in student_results]
    grades   = [r['grade']   for r in student_results]

    class_avg  = sum(averages) / len(averages)
    max_avg    = max(averages)
    min_avg    = min(averages)
    max_student = student_names[averages.index(max_avg)]
    min_student = student_names[averages.index(min_avg)]

    # Grade distribution
    grade_count = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for g in grades:
        grade_count[g] += 1

    # Subject-wise averages
    subject_avgs = []
    for j in range(len(subjects)):
        col = [student_marks[i][j] for i in range(len(student_names))]
        subject_avgs.append(sum(col) / len(col))

    print()
    print_header("CLASS STATISTICS")
    print(f"  Total Students  : {len(student_names)}")
    print(f"  Class Average   : {colored(f'{class_avg:.1f}', Colors.BOLD)}")
    print(f"  Highest Average : {colored(f'{max_avg:.1f}', Colors.GREEN)}  ({max_student})")
    print(f"  Lowest Average  : {colored(f'{min_avg:.1f}', Colors.RED)}  ({min_student})")

    print()
    print(colored("  Grade Distribution:", Colors.CYAN))
    for grade, count in grade_count.items():
        bar   = "█" * count
        color = grade_color(grade)
        print(f"    {grade} : {colored(bar, color)} {count}")

    print()
    print(colored("  Subject-wise Averages:", Colors.CYAN))
    for subject, avg in zip(subjects, subject_avgs):
        print(f"    {subject:<12}: {avg:.1f}")


def search_student(student_names, student_results, student_marks, subjects):
    """Search for a student by name and display their details."""
    print()
    query = input("  Enter student name to search: ").strip().lower()
    found = False

    for i, name in enumerate(student_names):
        if query in name.lower():
            found = True
            result = student_results[i]
            marks  = student_marks[i]
            color  = grade_color(result['grade'])

            print()
            print_section(f"RESULT: {name}")
            for subject, mark in zip(subjects, marks):
                print(f"    {subject:<12}: {mark:.1f}")
            print(f"    {'Average':<12}: {result['average']:.1f}")
            print(colored(f"    Grade        : {result['grade']}", color))
            print(f"    Comment      : {result['comment']}")

    if not found:
        print(colored("  ✗  No student found with that name.", Colors.RED))


def save_results(student_names, student_marks, student_results, subjects, class_avg):
    """Save results to a timestamped text file."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = f"results_{timestamp}.txt"

    try:
        with open(filename, 'w') as f:
            f.write("STUDENT GRADE CALCULATOR – RESULTS\n")
            f.write(f"Generated on : {datetime.datetime.now().strftime('%d-%b-%Y %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")

            f.write(f"{'No.':<4} {'Name':<20} ")
            for s in subjects:
                f.write(f"{s[:8]:>8} ")
            f.write(f"{'Avg':>8} {'Grade':>6}\n")
            f.write("-" * 60 + "\n")

            for i, (name, marks, result) in enumerate(zip(student_names, student_marks, student_results), 1):
                f.write(f"{i:<4} {name:<20} ")
                for m in marks:
                    f.write(f"{m:>8.1f} ")
                f.write(f"{result['average']:>8.1f} {result['grade']:>6}\n")

            f.write("\n" + "=" * 60 + "\n")
            f.write(f"Class Average : {class_avg:.1f}\n")

        print(colored(f"\n  ✔  Results saved to '{filename}'", Colors.GREEN))
    except IOError as e:
        print(colored(f"\n  ✗  Could not save file: {e}", Colors.RED))


# ── Menu system ───────────────────────────────────────────────

def show_menu():
    print()
    print(colored("  MENU", Colors.BOLD))
    print("  1. View Results Table")
    print("  2. View Class Statistics")
    print("  3. Search for a Student")
    print("  4. Save Results to File")
    print("  5. Exit")
    print()


def menu_loop(student_names, student_marks, student_results, subjects):
    """Interactive post-entry menu."""
    averages  = [r['average'] for r in student_results]
    class_avg = sum(averages) / len(averages)

    while True:
        show_menu()
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == '1':
            display_results(student_names, student_marks, student_results, subjects)

        elif choice == '2':
            display_statistics(student_names, student_results, subjects, student_marks)

        elif choice == '3':
            search_student(student_names, student_results, student_marks, subjects)

        elif choice == '4':
            save_results(student_names, student_marks, student_results, subjects, class_avg)

        elif choice == '5':
            print()
            print(colored("  Thank you for using the Grade Calculator! Goodbye!", Colors.GREEN))
            print(colored("  " + "=" * 58, Colors.BLUE))
            break

        else:
            print(colored("  ⚠  Invalid choice. Please enter a number from 1 to 5.", Colors.YELLOW))


# ── Entry point ───────────────────────────────────────────────

def main():
    os.system('cls' if os.name == 'nt' else 'clear')

    print_header("STUDENT GRADE CALCULATOR")
    print(colored("  Week 2 Project — Control Flow & Data Structures\n", Colors.CYAN))

    # Allow customizable subjects (defaults provided)
    print("  Default subjects: Math, Science, English")
    custom = input("  Use default subjects? (y/n): ").strip().lower()
    if custom == 'n':
        num_subjects = get_valid_int("  How many subjects? (min 1): ", min_val=1)
        subjects = []
        for j in range(num_subjects):
            subjects.append(get_non_empty_string(f"  Subject {j+1} name: "))
    else:
        subjects = ["Math", "Science", "English"]

    print()
    num_students = get_valid_int("  Enter number of students: ", min_val=1)

    # Collect all data
    student_names, student_marks, student_results = collect_students(num_students, subjects)

    # Show results immediately, then enter menu
    display_results(student_names, student_marks, student_results, subjects)
    display_statistics(student_names, student_results, subjects, student_marks)

    menu_loop(student_names, student_marks, student_results, subjects)


if __name__ == "__main__":
    main()
