"""
Mini Project 4: Time Capsule – Letters to Your Future Self
A menu-driven Python application that stores messages until their unlock date.
"""

import json
from datetime import datetime, date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("capsules.json")
DATE_FORMAT = "%d-%m-%Y"


class Capsule:
    """Represents one time capsule."""

    def __init__(self, title: str, message: str, unlock_date: date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def is_ready(self, today: date | None = None) -> bool:
        """A capsule is ready on or after its unlock date."""
        today = today or date.today()
        return today >= self.unlock_date

    def days_remaining(self, today: date | None = None) -> int:
        today = today or date.today()
        return max(0, (self.unlock_date - today).days)

    def to_dict(self) -> dict:
        """Convert the capsule to a dictionary for JSON storage."""
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Capsule":
        """Create a capsule from a dictionary loaded from JSON."""
        unlock_date = datetime.strptime(data["unlock_date"], DATE_FORMAT).date()
        return cls(data["title"], data["message"], unlock_date)


def load_capsules() -> list[Capsule]:
    """Load saved capsules. A missing file means there are no saved capsules."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            saved_data = json.load(file)

        if not isinstance(saved_data, list):
            raise ValueError("The saved file must contain a list.")

        capsules = []
        for item in saved_data:
            capsules.append(Capsule.from_dict(item))
        return capsules

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(f"Could not load saved capsules: {error}")
        print("Starting with an empty capsule list. The original file was not changed.")
        return []


def save_capsules(capsules: list[Capsule]) -> None:
    """Save all capsules to the JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([capsule.to_dict() for capsule in capsules],
                  file, indent=4, ensure_ascii=False)


def find_capsule(capsules: list[Capsule], title: str) -> Capsule | None:
    """Find a capsule by title, ignoring letter case and surrounding spaces."""
    title = title.strip().casefold()
    for capsule in capsules:
        if capsule.title.casefold() == title:
            return capsule
    return None


def read_unlock_date() -> date:
    """Ask for a valid DD-MM-YYYY date that is today or in the future."""
    while True:
        raw_date = input("Enter unlock date (DD-MM-YYYY): ").strip()
        try:
            unlock_date = datetime.strptime(raw_date, DATE_FORMAT).date()
            # Reject alternate formats that strptime might otherwise accept.
            if unlock_date.strftime(DATE_FORMAT) != raw_date:
                raise ValueError
            if unlock_date < date.today():
                print("Unlock date cannot be in the past. Please try again.")
                continue
            return unlock_date
        except ValueError:
            print("Invalid date. Use DD-MM-YYYY (for example, 15-01-2027).")


def create_capsule(capsules: list[Capsule]) -> None:
    title = input("Enter title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    if find_capsule(capsules, title):
        print("A capsule with that title already exists.")
        return

    message = input("Enter message: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    unlock_date = read_unlock_date()
    capsules.append(Capsule(title, message, unlock_date))
    save_capsules(capsules)
    print("Capsule sealed and saved.")


def view_capsules(capsules: list[Capsule]) -> None:
    if not capsules:
        print("No capsules have been created yet.")
        return

    today = date.today()
    print("\n--- YOUR CAPSULES ---")
    for number, capsule in enumerate(capsules, start=1):
        status = "Ready" if capsule.is_ready(today) else "Locked"
        print(f"{number}. {capsule.title} | Unlock date: "
              f"{capsule.unlock_date.strftime(DATE_FORMAT)} | Status: {status}")


def open_capsule(capsules: list[Capsule]) -> None:
    title = input("Enter capsule title: ").strip()
    capsule = find_capsule(capsules, title)

    if capsule is None:
        print("Capsule not found.")
    elif capsule.is_ready():
        print(f"\n--- {capsule.title} ---")
        print(capsule.message)
    else:
        print(f"This capsule is locked. Come back in "
              f"{capsule.days_remaining()} days.")


def next_capsule_to_unlock(capsules: list[Capsule]) -> None:
    locked_capsules = [capsule for capsule in capsules if not capsule.is_ready()]
    if not locked_capsules:
        print("There are no locked capsules.")
        return

    next_capsule = min(locked_capsules, key=lambda capsule: capsule.unlock_date)
    print(f"Next to unlock: {next_capsule.title}")
    print(f"Unlock date: {next_capsule.unlock_date.strftime(DATE_FORMAT)}")
    print(f"Days remaining: {next_capsule.days_remaining()}")
    # Do not display the message of a locked capsule.


def show_menu() -> None:
    print("\n===== TIME CAPSULE =====")
    print("1. Create a capsule")
    print("2. View all capsules")
    print("3. Open a capsule")
    print("4. Next capsule to unlock")
    print("5. Exit")


def main() -> None:
    capsules = load_capsules()
    if DATA_FILE.exists():
        print(f"Loaded {len(capsules)} capsule(s).")
    else:
        print("No saved file found. Starting a new collection.")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_capsule(capsules)
        elif choice == "2":
            view_capsules(capsules)
        elif choice == "3":
            open_capsule(capsules)
        elif choice == "4":
            next_capsule_to_unlock(capsules)
        elif choice == "5":
            save_capsules(capsules)
            print("Capsules saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
