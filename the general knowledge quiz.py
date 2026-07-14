def general_knowledge_quiz():
    score = 0  # Initialize score

    # Question 1
    answer1 = input("What is the capital of France? ").strip().lower()
    if answer1 == "paris":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is Paris.")

    # Question 2
    answer2 = input("Who wrote 'Hamlet'? ").strip().lower()
    if answer2 in ["william shakespeare", "shakespeare"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is William Shakespeare.")

    # Question 3
    answer3 = input("What is the largest planet in our solar system? ").strip().lower()
    if answer3 == "jupiter":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is Jupiter.")

    # Final Score
    print(f"\nYour final score is {score}/3")


# Run the quiz
if __name__ == "__main__":
    general_knowledge_quiz()
