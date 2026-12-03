import os
import re
import matplotlib.pyplot as plt

DATA_DIR = ""


def load_students():
    students = {}
    with open(os.path.join(DATA_DIR, "students.txt")) as f:
        for line in f:
            line = line.strip()
            if line:
                students[line[3:].strip()] = line[:3]
    return students


def load_assignments():
    with open(os.path.join(DATA_DIR, "assignments.txt")) as f:
        lines = [line.strip() for line in f if line.strip()]
    assignments = {}
    for i in range(0, len(lines), 3):
        assignments[lines[i]] = (lines[i + 1], int(lines[i + 2]))
    return assignments


def load_submissions():
    submissions = []
    folder = os.path.join(DATA_DIR, "submissions")
    for filename in os.listdir(folder):
        with open(os.path.join(folder, filename)) as f:
            for line in f:
                line = line.strip()
                if line:
                    # accept "|", commas, or whitespace as separators
                    sid, aid, percent = re.split(r"[|,\s]+", line)[:3]
                    submissions.append((sid, aid, float(percent)))
    return submissions


def student_grade(students, assignments, submissions):
    name = input("What is the student's name: ")
    if name not in students:
        print("Student not found")
        return

    sid = students[name]
    points_by_id = {aid: pts for aid, pts in assignments.values()}
    total_points = sum(points_by_id.values())

    earned = 0
    for s_id, aid, percent in submissions:
        if s_id == sid and aid in points_by_id:
            earned += points_by_id[aid] * percent / 100

    print(f"{round(earned / total_points * 100)}%")


def get_scores(assignments, submissions):

    name = input("What is the assignment name: ")
    if name not in assignments:
        print("Assignment not found")
        return None
    aid = assignments[name][0]
    return [percent for _, a, percent in submissions if a == aid]


def assignment_stats(assignments, submissions):
    scores = get_scores(assignments, submissions)
    if scores is None:
        return
    print(f"Min: {round(min(scores))}%")
    print(f"Avg: {round(sum(scores) / len(scores))}%")
    print(f"Max: {round(max(scores))}%")


def assignment_graph(assignments, submissions):
    scores = get_scores(assignments, submissions)
    if scores is None:
        return
    plt.hist(scores, bins=[0,5,10,15,20,25,30,35,40,45,50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100])
    plt.xlabel("score (%)")
    plt.ylabel("submissions")
    plt.show()


def main():
    students = load_students()
    assignments = load_assignments()
    submissions = load_submissions()

    print("1. Student grade")
    print("2. Assignment statistics")
    print("3. Assignment graph")
    print()
    choice = input("Enter your selection: ")

    if choice == "1":
        student_grade(students, assignments, submissions)
    elif choice == "2":
        assignment_stats(assignments, submissions)
    elif choice == "3":
        assignment_graph(assignments, submissions)


main()