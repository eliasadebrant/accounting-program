from user import User
import json


def ask(question, poss_answers):
    print(question)
    i = 1
    for answer in poss_answers:
        print(str(i) + ". " + answer)
        i += 1

    answer =input("Answer: ")
    return answer
    


        
def login():
    """
    Log in the user. If the user does exist we return true, else false
    """
    username = ask("What is your username?", [])
    password = ask("What is your password?", [])
    # Loading user data
    with open("userdata.json", "r") as file:
        users = json.load(file)["users"]
    for user in users:
        if user["username"] == username and user["password"] == password:
            print("Loggin in as " + user["name"])
            return True
    return False
        
    

def create_user():
    """
    Add an instance of user with username, password and name to
    userdata.json
    """
    name = ask("What is your name?", [])
    username = ask("Choose your username?", [])
    password = ask("Choose your password?", [])

    # Loading user data
    with open("userdata.json", "r") as file:
        data = json.load(file)

    for user in data["users"]:
        if (user["username"] == username or user["password"] == password):
            print("Username or password already taken, try another")
            create_user()
    data["users"].append({"username": username, "password": password, "name": name})
    act_user = User(username, password, name)
    
    with open("userdata.json", "w") as file:
            json.dump(data, file, indent=4)
    return


    



def main():
    print("----- FREE AND SIMPLE ACCOUNTING SOFTWARE ------")
    choice = ask("Do you want to log in or sign up?", ["Log in", "Sign up"])
    if choice == "1":
        if(login()): 
            print("you are logged in")
        else:
            print("Unsuccessful login. Try again or create an account.")
            main()


    elif choice == "2":
        create_user()
    
    
    return

if __name__ == "__main__":
    main()