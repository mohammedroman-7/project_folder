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
        
        # app.py

tasks = []

def add_task(task_name):
    tasks.append(task_name)
    print(f"Task '{task_name}' added!")

def list_tasks():
    if tasks:
        print("Tasks:")
        for task in tasks:
            print(f"- {task}")
    else:
        print("No tasks available.") 
        
        # app.py

def send_notification(message):
    print(f"Notification: {message}")
    
    <<<<<<< HEAD
print("Login successful!")
=======
print("Task added!")
>>>>>>> feature/task-management
