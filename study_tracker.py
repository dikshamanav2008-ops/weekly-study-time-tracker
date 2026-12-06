import csv
import numpy
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

sessions = [
    [1, "Python", 45],
    [1, "Maths", 30],
    [2, "Python", 60],
    [2, "Physics", 40],
    [3, "Maths", 50],
    [3, "Python", 35],
    [4, "Physics", 45],
    [5, "Maths", 60],
    [6, "Python", 90],
    [7, "Physics", 30]
]

print("Weekly Study Time Tracker")
print("Project started successfully!")
def add_session():
    try:
        day = int(input("Enter day (1-7): "))
        subject = input("Enter subject: ")
        minutes = int(input("Enter study time in minutes: "))

        if 1 <= day <= 7 and subject.strip() and minutes > 0:
            sessions.append([day, subject, minutes])
            print("Session added successfully!")
        else:
            print("Invalid input!")

    except ValueError:
        print("Please enter valid numbers.")


def view_sessions():
    print("\n----- ALL STUDY SESSIONS -----")

    for session in sessions:
        print(days[session[0] - 1],
              "|", session[1],
              "|", session[2], "minutes")


def weekly_summary():
    total = 0

    for session in sessions:
        total += session[2]

    print("\nTotal study time:", total, "minutes")
    print("Total sessions:", len(sessions))


def display_analysis():
    study_times = np.array([session[2] for session in sessions])

    print("\n----- NUMPY ANALYSIS -----")
    print("Average study time:", np.mean(study_times), "minutes")
    print("Maximum study time:", np.max(study_times), "minutes")
    print("Minimum study time:", np.min(study_times), "minutes")

    df = pd.DataFrame(
        sessions,
        columns=["Day Number", "Subject", "Minutes"]
    )

    df["Day"] = df["Day Number"].apply(
        lambda x: days[x - 1]
    )

    print("\n----- PANDAS DATA -----")
    print(df)

    print("\n----- SUBJECT-WISE STUDY TIME -----")
    print(df.groupby("Subject")["Minutes"].sum())


def display_chart():
    daily_data = []

    for day in range(1, 8):
        total = 0

        for session in sessions:
            if session[0] == day:
                total += session[2]

        daily_data.append(total)

    plt.bar(days, daily_data)
    plt.xlabel("Days")
    plt.ylabel("Study Time (Minutes)")
    plt.title("Weekly Study Time Tracker")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

def calculate_total_recursive(index=0):
    if index == len(sessions):
        return 0

    return sessions[index][2] + calculate_total_recursive(index + 1)

class StudyTracker:
    def __init__(self):
        self.sessions = sessions

    def show_total(self):
        total = calculate_total_recursive()
        print("\nTotal Study Time:", total, "minutes")


class WeeklyTracker(StudyTracker):
    def show_weekly_report(self):
        print("\n----- WEEKLY REPORT -----")
        self.show_total()
        print("Total Sessions:", len(self.sessions))

tracker = WeeklyTracker()

while True:
    print("\n===== WEEKLY STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View All Sessions")
    print("3. Weekly Summary")
    print("4. Display Chart")
    print("5. Data Analysis")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_session()

    elif choice == "2":
        view_sessions()

    elif choice == "3":
        tracker.show_weekly_report()

    elif choice == "4":
        display_chart()

    elif choice == "5":
        display_analysis()

    elif choice == "6":
        print("Thank you for using Study Tracker!")
        break

    else:
        print("Invalid choice! Try again.")


