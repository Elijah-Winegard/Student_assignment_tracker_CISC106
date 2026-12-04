
from drafter import *
from dataclasses import dataclass
from datetime import datetime
from typing import Any
  


set_website_title("Student Assignment Tracker")
set_site_information(
    author="Elijah Winegard",
    description="Tracks student assignments",
    sources="Thanks to the Drafter docs and my study group.",
    planning=["plan.pdf", "design.pdf"],
    links=["https://github.com/Elijah-Winegard/Student_assignment_tracker_CISC106"]
)
hide_debug_information()
set_website_framed(False)


# Stores information about one assignment
@dataclass
class Assignment:
    name: str
    course: str
    due_date: str
    completed: bool


# Stores information shared between website pages
@dataclass
class State:
    assignments: list[Assignment]
    assignment_name: str
    assignment_course: str
    assignment_due_date: str
    filter_course: str


# CHECKS WHETHER A DATE IS VALID

def is_valid_due_date(due_date: str) -> bool:
    """Checks whether a date follows the MM/DD/YYYY format."""

    try:
        # Converts the date string into a datetime object.
        # This checks whether the entered date is a real calendar date.
        parsed_date = datetime.strptime(due_date, "%m/%d/%Y")

        # Converts the date back into a string.
        # Checks whether the original date matches MM/DD/YYYY exactly.
        return parsed_date.strftime("%m/%d/%Y") == due_date

    except ValueError:
        # Returns False if Python cannot convert the entered date.
        return False



# HOME PAGE
@route
def index(state: State) -> Page:
    """Displays the home page and navigation buttons."""

    return Page(state, [
        Header("Student Assignment Tracker"),
        "Welcome! Keep track of your school assignments.",

        "\nInstructions:",
        "\n• Use Add Assignment to enter new assignments.",
        "\n• Use View All Assignments to see every assignment.",
        "\n• Use Upcoming Assignments to view work that is due soon.",
        "\n• Use Completed Assignments to view finished work.",
        "\n• Use Filter by Class to see assignments for a specific course.",
        "\n",

        Button("Add Assignment", "add_assignment"),
        Button("View All Assignments", "all_assignments"),
        Button("Upcoming Assignments", "upcoming_assignments"),
        Button("Completed Assignments", "completed_assignments"),
        Button("Filter by Class", "classes")
    ])


# PAGE FOR ADDING AN ASSIGNMENT
@route
def add_assignment(state: State) -> Page:
    """Displays the input fields for creating a new assignment."""

    return Page(state, [
        Header("Add a New Assignment"),
        "Enter an assignment name, class, and due date.",
        "Use MM/DD/YYYY for the due date, such as 11/25/2026.",
        "All fields are required.",
        "\nAssignment Name:",
        TextBox("assignment_name", state.assignment_name),
