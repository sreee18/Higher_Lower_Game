#display art
from art import logo,vs
from game_data import data
import random
print(logo)
#generate a random account from game data
def check_answer(user_guess,a_followers,b_followers):
    if a_followers>b_followers:
        if user_guess=='a':
            return True
        else:
            return False
    elif  b_followers>a_followers:
        if user_guess=='b':
            return True
        else:
            return False    
score=0
game_should_continue=True
account_b=random.choice(data)
while game_should_continue:           
    account_a= account_b
    account_b=r
    random.choice(data)
    if account_a==account_b:
        account_b=random.choice(data)
    #Format the account data
    account_name=account_a["name"]
    account_desc=account_a["description"]
    account_country=account_a["country"]
    print(f"Compare A:{account_name}, a {account_desc} from {account_country}")
    print(vs)
    account_name=account_b["name"]
    account_desc=account_b["description"]
    account_country=account_b["country"]
    print(f"Against B:{account_name}, a {account_desc} from {account_country}")
    #Ask user for guess
    guess=input("Who has more followers? Type 'A' or 'B'").lower()
    #Check if user is correct
    a_follower_count=account_a["follower_count"]
    b_follower_count=account_b["follower_count"]
    is_correct=check_answer(guess, a_follower_count,b_follower_count)
    #give user feedback 
    #track their score
    if is_correct:
        score+=1
        print(f"You're correct.Currect score: {score}")
    else:
        print(f"Sorry, that's wrong.Final score: {score}") 
        game_should_continue=False
        

