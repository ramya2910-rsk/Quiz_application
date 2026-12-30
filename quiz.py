questions = ["what is the capital of India?",
             "What is National fruit of India?",
             "What is National animal of India?"
             ]
answer = ["New Delhi","Mango","Tiger"]
def show_questions():
    for i, question in enumerate(questions):
            print(f"{i + 1}. {question}")
    
def check_answer(i):
     user_answer = input("Your answer: ")
     while not user_answer.strip():
        user_answer = input("Please enter an answer: ")
     if user_answer.strip().casefold() == answer[i].casefold():
        print("Correct!")
        return True
     else:
        print(f"Incorrect. The answer is {answer[i]}.")
        return False    
     
def play_quiz():
    play_again = "yes"
    
    while play_again == "yes":
        score = 0

        for i in range(len(questions)):

            # Display the question
            print(f"{i + 1}. {questions[i]}")

            # Check the answer
            if check_answer(i):
                score += 1

        
        print(f"Final score: {score}/{len(questions)}")
        if score == 3:
          print("Excellent!")
        elif score == 2:
            print("Good Job!")
        elif score == 1:
            print("Keep practising")
        else:
            print("Don't give up")        
        # Ask to play again
        play_again = input("Do you want to play again? (yes/no): ").strip().casefold()
play_quiz()
