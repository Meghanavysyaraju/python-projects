# Flashcard Quizzer 📚

flashcards = {
    "What is the capital of France?": "Paris",
    "Who developed Python programming language?": "Guido van Rossum",
    "What is 5 x 6?": "30",
    "Which planet is known as the Red Planet?": "Mars",
    "What is the chemical symbol of water?": "H2O"
}

print("📝 Welcome to Flashcard Quizzer!")
score = 0

for question, answer in flashcards.items():
    print("\n" + question)
    user_answer = input("Your answer: ").strip()

    if user_answer.lower() == answer.lower():
        print("✅ Correct!")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer is: {answer}")

print("\n🎯 Quiz Finished!")
print(f"Your Score: {score}/{len(flashcards)}")
