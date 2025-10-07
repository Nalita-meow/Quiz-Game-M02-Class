
print("=======================================")
print(" Welcome to the Fun Facts Challenge! ")
print("=======================================")
print("Answer the following 7 questions to test your knowledge.\n")

num_correct = 0
total_questions = 7

answer1 = input("1 What is 12 + 8? ")
if answer1.strip() == "20":
    print("Correct! Math genius! \n")
    num_correct += 1
else:
    print(" Oops! The correct answer was 20.\n")

answer2 = input("2 What is the capital city of Japan? ")
if answer2.strip().lower() == "tokyo":
    print("Correct! You know your geography! \n")
    num_correct += 1
else:
    print("Nope! The correct answer was Tokyo.\n")

print("3 What is the most famous street in Barcelona for shopping and street performances?")
print("A) Passeig de Gràcia")
print("B) Via Laietana")
print("C) La Rambla")
answer3 = input("Your answer (A/B/C): ")
if answer3.lower().strip() == "c":
    print(" Correct! Most famous street in Barcelona is La Rambla. \n")
    num_correct += 1
else:
    print("Sorry, the correct answer was C) La Rambla.\n")

answer4 = input("4 How many countries are there in the world today (as of 2025)? ")
if answer4.strip() == "195":
    print("Correct! You nailed it! \n")
    num_correct += 1
else:
    print("Incorrect. There are 195 countries.\n")

answer5 = input("5 What programming language are you using right now? ")
if answer5.strip().lower() == "python":
    print("Correct! Python power!\n")
    num_correct += 1
else:
    print("Nope, it’s Python!\n")

answer6 = input("6 Python can replace Excel for handling a large dataset. (True/False)")
if answer6.lower().strip() == "true":
    print("Correct! Python is better than Excel for large dataset and automation.\n")
    num_correct +=1
else:
    print("Incorrect! the answer is True.\n")

answer7= input("7 What is the name of the Python library commonly used for data analysis? ")
if answer7.lower().strip() == "pandas":
    print("Correct! Pandas is a powerful library for data analysis.\n")
    num_correct +=1
else:
    print("Incorrect")

# Final Score
print("\n=======================================")
print("Quiz Complete!")
print(f"You got {num_correct} out of {total_questions} correct.")
percentage = (num_correct / total_questions) * 100
print("Your score:", int(percentage), "%")

# Friendly message based on performance
if percentage == 100:
    print("Perfect score! You're awesome.")
elif percentage >= 60:
    print("Great job! You are learning fast.")
else:
    print("Don’t worry, keep learning and you’ll get there next time.")

print("=======================================")
print("Thanks for playing the Fun Facts Challenge!")
print("=======================================")
