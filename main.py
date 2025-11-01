#Rock Paper Scissors in Python
import random
print("Welcome to Rock,Paper,Scissors Game that are built Using Python")

user= input("Your Choice : ").lower()
choices= ["rock","paper","scissors"]
comp= random.choice(choices)

print("Computer Choose :", comp)
if user==comp:
    print("it's a tie")
elif (user=="rock" and comp=="scissors")or \
          (user=="paper"and comp=="rock") or \
          (user=="scissors" and comp=="paper") :
          print("You Win !")
else:
       print("Computer Wins !")