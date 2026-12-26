"""CampusBot terminal interface."""
from textwrap import fill

from chatbot import categories, get_response, sample_questions
from data_loader import load_knowledge_base


def heading(title):
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def display_menu():
    heading("CAMPUSBOT  /  College Enquiry Assistant")
    print("1. Start Conversation\n2. View Available Categories")
    print("3. View Sample Questions\n4. Help\n5. Exit Application")


def display_categories(entries):
    heading("AVAILABLE CATEGORIES")
    for number, name in enumerate(categories(entries), 1):
        print(f"{number:2}. {name}")


def display_sample_questions(entries):
    heading("SAMPLE QUESTIONS")
    for question in sample_questions(entries):
        print(f"  - {question}")


def display_help():
    heading("HELP")
    print("Choose 1 and ask one question at a time, such as 'Library hours?'")
    print("Choose 2 for categories or 3 for sample questions.")
    print("In chat, type menu or back to return to the main menu.")
    print("Type exit or quit to close CampusBot, or choose 5 on the menu.")


def start_conversation(entries):
    """Return True when the user wants to close the entire application."""
    heading("CAMPUSBOT CHAT")
    print("menu / back = main menu    exit / quit = close")
    print("CampusBot: Hello! How can I help you today?")
    while True:
        question = input("\nYou: ").strip()
        command = question.lower()
        if command in ("menu", "back"):
            return False
        if command in ("exit", "quit"):
            return True
        answer = get_response(question, entries)
        print(fill(answer, width=72, initial_indent="CampusBot: ",
                   subsequent_indent=" " * 11))


def main():
    try:
        entries = load_knowledge_base()
    except ValueError as error:
        print(f"Could not load knowledge_base.json. {error}")
        return

    print("Welcome to CampusBot! All college information is fictional.")
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip().lower()
        if choice in ("5", "exit", "quit"):
            return
        if choice == "1":
            if start_conversation(entries):
                return
        elif choice == "2":
            display_categories(entries)
        elif choice == "3":
            display_sample_questions(entries)
        elif choice == "4":
            display_help()
        else:
            print("Invalid choice. Please enter 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
    print("Thanks for using CampusBot. Goodbye!")
