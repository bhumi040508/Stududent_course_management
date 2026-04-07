# File name
FILE_NAME = "feedback.txt"

# 1. Add Feedback
def add_feedback():
    name = input("Enter student name: ")
    feedback = input("Enter feedback: ")

    with open(FILE_NAME, "a") as file:
        file.write(name + " : " + feedback + "\n")

    print("Feedback added successfully!\n")


# 2. View All Feedback
def view_feedback():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.readlines()

            if len(data) == 0:
                print("No feedback available.\n")
            else:
                print("\n--- All Feedback ---")
                for line in data:
                    print(line.strip())
                print()

    except FileNotFoundError:
        print("No feedback file found.\n")


# 3. Search Feedback
def search_feedback():
    keyword = input("Enter keyword to search: ").lower()
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                if keyword in line.lower():
                    print(line.strip())
                    found = True

        if not found:
            print("No matching feedback found.\n")

    except FileNotFoundError:
        print("No feedback file found.\n")


# 4. Analyze Feedback
def analyze_feedback():
    positive_words = ["good", "excellent", "great", "nice", "awesome"]
    negative_words = ["bad", "poor", "worst", "boring", "slow"]

    pos_count = 0
    neg_count = 0

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                text = line.lower()

                for word in positive_words:
                    pos_count += text.count(word)

                for word in negative_words:
                    neg_count += text.count(word)

        print("\n--- Feedback Analysis ---")
        print("Positive words count:", pos_count)
        print("Negative words count:", neg_count)

        if pos_count > neg_count:
            print("Overall Feedback: Positive\n")
        elif neg_count > pos_count:
            print("Overall Feedback: Negative\n")
        else:
            print("Overall Feedback: Neutral\n")

    except FileNotFoundError:
        print("No feedback file found.\n")


# Main Menu
while True:
    print("----- Student Feedback System -----")
    print("1. Add Feedback")
    print("2. View All Feedback")
    print("3. Search Feedback")
    print("4. Analyze Feedback")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_feedback()

    elif choice == 2:
        view_feedback()

    elif choice == 3:
        search_feedback()

    elif choice == 4:
        analyze_feedback()

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.\n")
