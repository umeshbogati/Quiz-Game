def run_quiz():
    questions = [
        {
            "question": "1. What is the capital of Nepal?",
            "options": ["A. Kathmandu", "B. Pokhara", "C. Lalitpur", "D. Bhaktapur"],
            "answer": "A"
        },
        {
            "question": "2. How many continents are there in the world?",
            "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
            "answer": "C"
        },
        {
            "question": "3. Who is known as the father of computers?",
            "options": ["A. Alan Turing", "B. Charles Babbage", "C. Bill Gates", "D. Steve Jobs"],
            "answer": "B"
        },
        {
            "question": "4. Which planet is known as the Red Planet?",
            "options": ["A. Venus", "B. Jupiter", "C. Saturn", "D. Mars"],
            "answer": "D"
        },
        {
            "question": "5. What is the largest mammal in the world?",
            "options": ["A. African Elephant", "B. Blue Whale", "C. Giraffe", "D. Whale Shark"],
            "answer": "B"
        },
        {
            "question": "6. In which year did World War II end?",
            "options": ["A. 1939", "B. 1942", "C. 1945", "D. 1950"],
            "answer": "C"
        },
        {
            "question": "7. Which is the smallest prime number?",
            "options": ["A. 1", "B. 2", "C. 3", "D. 5"],
            "answer": "B"
        },
        {
            "question": "8. Who wrote the play 'Romeo and Juliet'?",
            "options": ["A. William Wordsworth", "B. William Blake", "C. William Shakespeare", "D. John Milton"],
            "answer": "C"
        },
        {
            "question": "9. What is the chemical symbol for water?",
            "options": ["A. O2", "B. CO2", "C. H2O", "D. HO2"],
            "answer": "C"
        },
        {
            "question": "10. Which gas do humans need to breathe in to survive?",
            "options": ["A. Carbon Dioxide", "B. Oxygen", "C. Nitrogen", "D. Helium"],
            "answer": "B"
        }
    ]

    score = 0
    print("Welcome to the Multiple Choice Quiz! \n")

    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)

        user_answer = input("Choose your answer (A/B/C/D): ").strip().upper()

        if user_answer == q["answer"]:
            score += 1

    print(f"\nYour score is {score}/{len(questions)}")

    if score > 7:
        print(" Well done!")
    elif score > 5:
        print(" Good!")
    else:
        print("Work hard!")

if __name__ == "__main__":
    run_quiz()
