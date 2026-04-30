def log_keys():
    print("Type something (type 'exit' to stop):")

    with open("keylog.txt", "a") as file:
        while True:
            text = input()   # User types voluntarily
            if text.lower() == "exit":
                print("Logging stopped.")
                break
            
            file.write(text + "\n")  # Save input to file

log_keys()