import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_image = [rock, paper, scissors]
user_choice = int (input("what do you choose? 0 for rock,1 for paper,2 for scissors\n"))
if(user_choice >=0 and user_choice <= 2):
    print(game_image[user_choice])
computer_choice = random .randint(0, 2)
print("computer chose:")
print(game_image[computer_choice])
if user_choice == computer_choice:
    print ("it is  draw!!")
elif user_choice == 0 and computer_choice == 1:
    print ("you lose")
elif user_choice == 0 and computer_choice == 2:
    print ("you win !!")
elif user_choice == 1 and computer_choice == 0:
    print ("you win !!")
elif user_choice == 1 and computer_choice == 2:
    print ("you lose")
elif user_choice == 2 and computer_choice == 0:
    print ("you lose")
elif user_choice == 2 and computer_choice == 1:
    print ("you win !!")
else:
    print ("enter valid number")