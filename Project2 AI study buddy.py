#Rule based AI Python ChatBot

import datetime
import time

name= input("Namaste, Enter your name:")
presentHour= datetime.datetime.now().hour

if 5<= presentHour <=11:
    print("Good Morning", name)
elif 11<= presentHour <=17:
    print("Good Afternoon", name)
elif 17<= presentHour <=20:
    print("Good Evening", name)
else:
    print("Good Night", name)

print("Namaste! Welcome to your Chatbot.")
print("You can ask me the basic questions, Type 'bye' to exit from the bot.")

# ChatBot Memory Creation [Dictionay of Responses]
responses= {
    "hello": "Hi, welcome. How can i help you?",
    "how are you": "I am very fine. Thank you.",
    "who are you": "I am smart AI chatbot.",
    "motivate me": "Keep going. Every bug of your project makes you a better developer.",
    "happy": "Great to hear that",
    "what is python": "python is a popular programming language."
}

#Mehtod/Function to get response of ChatBot
def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
        
    return "I am not able to tell that yet. I will learn it soon."

#Take User Input
while True:
    userInput= input("Please ask the Question:")
    reply= getResponseOfBot(userInput)
    print("Bot Response:",reply)

    if 'bye' in userInput.lower():
        break