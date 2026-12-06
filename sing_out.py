queue = [("Annie", "Dancing Queen"), ("Allen", "Country Roads")]

def show_queue(queue):
    """Print everyone currently in the queue"""
    print("[the queue goes here]")

def add_singer(queue):
    """Ask for the singer an add them to the queue"""
    print("[add a singer]")

def remove_singer(queue):
    """Removes a singer from the queue"""
    print("[remove a singer]")

def run_app(queue):
    print("=" * 40)
    print("Welcome to Sing Out: A Karaoke Queue Manager")
    print("=" * 40)

    is_running = True

    while is_running:
        show_queue(queue)
        print()
        print("Options: add / remove / quit")
        command = input("> ")

        if command == "quit":
            is_running = False
            print("The queue is now closed. Goodnight!")
        elif command == "add":
            add_singer(queue)
        elif command == "remove":
            remove_singer(queue)
        else:
            print(f"Sorry, I dont know the command '{command}'.")

run_app(queue)