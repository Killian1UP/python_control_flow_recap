task = input("Enter your task: ")
priority = input("Priority (high/medium/low): ")
time_bound = input("Is it time-bound? (yes/no): ")

match priority:
    case "high":
        p = "is a high priority task"
        if time_bound == "yes" and priority == "high":
            print(f"Reminder: '{task}' {p} that requires immediate attention today!")
        elif time_bound == "no" and priority == "high":
            print(f"Note: '{task}' {p}, consider completing it when you have free time.")
    case "medium":
        q = "is a medium priority task"
        if time_bound == "yes" and priority == "medium":
            print(f"Reminder: '{task}' {q} that requires immediate attention today!")
        elif time_bound == "no" and priority == "medium":
            print(f"Note: '{task}' {q}, consider completing it when you have free time.")
    case "low":
        r = "is a low priority task"
        if time_bound == "yes" and priority == "low":
            print(f"Reminder: '{task}' {r} that requires immediate attention today!")
        elif time_bound == "no" and priority == "low":
            print(f"Note: '{task}' {r}, consider completing it when you have free time.")
