# General Knowledge Quiz in Python

print("=" * 50)
print("       WELCOME TO GENERAL KNOWLEDGE QUIZ")
print("=" * 50)

name = input("\nEnter your name: ")

print(f"\nHello {name}! Welcome to the GK Quiz.")
print("Choose the correct answer: A, B, C, or D")
print("-" * 50)

score = 0

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "2. Who is known as the Father of the Nation in India?",
        "options": ["A. Mahatma Gandhi", "B. Jawaharlal Nehru",
                    "C. Sardar Patel", "D. Subhas Chandra Bose"],
        "answer": "A"
    },
    {
        "question": "3. Which is the largest planet in our Solar System?",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
        "answer": "C"
    },
    {
        "question": "4. How many continents are there in the world?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "5. Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Mars", "C. Mercury", "D. Jupiter"],
        "answer": "B"
    },
    {
        "question": "6. Who invented the telephone?",
        "options": ["A. Thomas Edison", "B. Isaac Newton",
                    "C. Alexander Graham Bell", "D. Albert Einstein"],
        "answer": "C"
    },
    {
        "question": "7. Which is the largest ocean in the world?",
        "options": ["A. Indian Ocean", "B. Atlantic Ocean",
                    "C. Arctic Ocean", "D. Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "8. What is the national animal of India?",
        "options": ["A. Lion", "B. Elephant", "C. Tiger", "D. Leopard"],
        "answer": "C"
    },
    {
        "question": "9. Which gas do plants absorb from the atmosphere?",
        "options": ["A. Oxygen", "B. Carbon Dioxide",
                    "C. Nitrogen", "D. Hydrogen"],
        "answer": "B"
    },
    {
        "question": "10. Who wrote the Indian National Anthem?",
        "options": ["A. Rabindranath Tagore", "B. Bankim Chandra Chatterjee",
                    "C. Sarojini Naidu", "D. Mahatma Gandhi"],
        "answer": "A"
    }
]

# Start Quiz
for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    # Input validation
    while user_answer not in ["A", "B", "C", "D"]:
        print("Invalid input! Please enter A, B, C, or D.")
        user_answer = input("Enter your answer: ").upper()

    if user_answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer is {q['answer']}.")

    print("-" * 50)

# Final Result
percentage = (score / len(questions)) * 100

print("\n" + "=" * 50)
print("               QUIZ COMPLETED")
print("=" * 50)

print(f"Player Name : {name}")
print(f"Total Questions : {len(questions)}")
print(f"Correct Answers : {score}")
print(f"Wrong Answers : {len(questions) - score}")
print(f"Percentage : {percentage:.2f}%")

# Performance Message
if percentage >= 90:
    print("Performance : Excellent!")
elif percentage >= 70:
    print("Performance : Very Good!")
elif percentage >= 50:
    print("Performance : Good!")
else:
    print("Performance : Keep Practicing!")

print("\nThank you for playing the General Knowledge Quiz!")
print("=" * 50)