# app.py

def welcome_message():
    print("Welcome to the App!")

welcome_message()  # Call the function to print the message

# app.py

def user_login(username, password):
    stored_username = "admin"
    stored_password = "password123"
    if username == stored_username and password == stored_password:
        print("Login successful!")
    else:
        print("Invalid username or password.")
        
        
