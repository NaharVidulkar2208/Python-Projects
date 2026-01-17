# Greeting section
Robo1 = "\033[1m"+"____/____"+"\033[0m"
Robo2 = "\033[1m"+"| (+) (+) |"+"\033[0m"
Robo3 = "\033[1m"+"|_ -___- _|"+"\033[0m"
print(Robo1.center(50))
print(Robo2.center(50))
print(Robo3.center(50),"\n")
print(('\033[1m' + "Welcome to Rule Based Chatbot!!" + '\033[0m').center(60))
print(('\033[1m' + "~Desinged by Nahar Sudhakar Vidulkar" + '\033[0m').center(60))


import time
import datetime
from time import strftime

# Get current hour
current_hour = datetime.datetime.now().hour
show_time = strftime("%I:%M:%S %p")
show_date = strftime("%d-%m-%Y")
print("-------------------------------------------------------")
print(f"\nLogged in on {show_date} at {show_time}....")


# Greeting logic
if 0 <= current_hour < 12:
    greet = "Good Morning.. "
elif 12 <= current_hour < 18:
    greet = "Good Afternoon.. "
elif 18 <= current_hour < 21:
    greet = "Good Evening.. "
else:
    greet = "Good Night.. "

name = input("Your Good name: ")

if name == "Nahar":
	name = "Master"
print("\n-------------------------------------------------------")
print(f"Yooooo! {greet}{name}, Welcome to the AI Rule based Chatbot!!")
time.sleep(2)
print("-------------------------------------------------------")
print("You can exit from this program by writing 'bye'...")
print("-------------------------------------------------------")
print("BTW, My master calls me Pluto (^ ^)")
print(f"Nice to meet you {name}")
print("-------------------------------------------------------")
time.sleep(2)

# Brain of the bot
responses = {
    "hello": f"Namaste {name}, how are you?",
    "hii": f"Namaste {name}, how are you?",
    "yoo": f"Namaste {name}, how are you?",
    "fine": "Great to hear that!",
    "i am fine": "Great to hear that!",
    "who are you": "I am a rule-based  chatbot named Pluto.",
    "how are you": "I am fine thanks for asking..",
    "how's going": "Currently i am early stages of development.."
}
#Response Engine of bot
keys = str(responses.keys())

def botresponse(userquestion):
    userquestion = userquestion.lower()
    for key in responses:
        		if key in userquestion:
        			time.sleep(1)
        			print("Pluto:")
        			return responses[key]
        			
    if userquestion == "what":
        	print(f"Pluto: You can ask me-->")
        	return "\033[1m"+keys+"\033[0m"
        	
    return "Sorry, I didn't understand that."

while True:
    time.sleep(1)
    print("************************************")
    user = input("Ask me something: ")
    if "bye" in user.lower():
        print("Pluto: Goodbye! Have a nice day 😊")
        break
    reply = botresponse(user)
    print(reply)