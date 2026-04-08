def switch_example(choice):
    match choice:
        case 1:
            print("You selected Option 1")
        case 2:
            print("You selected Option 2")
        case 4:
            print("You selected Option 4")
        case _:
            print("Invalid choice")

# Example usage
num = int(input("Enter a number (1-3): "))
switch_example(num)

