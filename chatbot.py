# Chatbot recognizing datetime while talking to the user
import datetime
import time

from google import genai
client = genai.Client(api_key="abhay yafav")

name=input("enter your name:-")
presenthour=datetime.datetime.now().hour

if 5<= presenthour <=11:
    print("Good Morning",name)
elif 11<= presenthour <=17:
    print(" Good Afternoon",name)
elif 17<= presenthour <=20:
    print(" Good Evening",name)
else:
    print("Good Night",name)


#greeting by chatbot:-
# chatbot memory creation [dectionary of responses:-]
print("Namaste! Welcome to your chatbot:- ")
print("You can ask me a basic question:-")
responses={
    "hello":"Hi, welcome.how can i help you?",
     "how are you":"I am very fine.Thank you",
     "who are you":"i am smart AI chatbot",
     "motivate me":"keep going.every bug of your project make you a better developer",
     "happy":"Great to hear that ",
     "function kya hote hai ":"jakar chapter 7 padho "
}


def ai_response(question):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )
    return response.text

#method/function of chatbot:-
def getresponsesofbot(userquestion):
    global memory
    userquestion=userquestion.lower()
#memory 
    if "my name is" in userquestion:
        name = userquestion.replace("my name is", "").strip()
        memory["name"] = name
        return f"Nice to meet you, {name}!"

    if "what is my name" in userquestion:
        return f"Your name is {memory.get('name', 'I don’t know yet')}"
    
#dictionary
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]
    
#calculator
    try:
        answer = eval(userquestion)
        return f"The answer is: {answer}"
    except:
        pass
# gemini AI 
    return ai_response(userquestion)

#chathistory save 
def save_chat(user, bot):
    with open("chat_history.txt", "a", encoding="utf-8") as file:
        file.write(f"User: {user}\n")
        file.write(f"Bot : {bot}\n")
        file.write("-" * 40 + "\n")


# Take user input 
while True:
    userinput=input("please ask your question:-")
    reply=getresponsesofbot(userinput)
    print("bot responses:", reply)
    save_chat(userinput,reply)


    if "bye" in userinput.lower():
        break

