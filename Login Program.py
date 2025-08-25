import time

choose_username, choose_password, current_user = "null","null","null"

while True:

    print("the current user is", current_user)
    print('Please select from the following options' \
    '\n 1. Registration' \
    '\n 2. Logging in' \
    '\n 3. Displaying users'
    '\n 4. Exit')
    user_choice = input(': ')
    if user_choice == '1':
        print("Registration")
        print("Choose your username: ")
        choose_username = input(": ")

        print("Choose your password: ")
        choose_password = input(': ')

    elif user_choice == '2':
        print("Enter your username: ")
        chosen_username = input(': ')
        if chosen_username == choose_username:
            print("Please enter your Password: ")
            current_user = chosen_username
            chosen_password = input(": ")
            if chosen_password == choose_password:
                print("Login Success")
            else:
                print("Login Incorrect")
    elif user_choice == '3':
        print("User list" \
        "\n 1.", current_user)
        time.sleep(30)
    elif user_choice == '4':
        break