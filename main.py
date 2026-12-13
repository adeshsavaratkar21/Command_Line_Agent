
from tools import calculator, read_file


def main():

    print("===== Agentic AI Assistant =====")
    print("1. Calculator")
    print("2. Read Notes")

    choice = input("\nChoose an option (1 or 2): ")

    if choice == "1":
        expression = input("Enter calculation: ")

        result = calculator(expression)

        print("Result:", result)

    elif choice == "2":
        result = read_file()

        print("\nFile Contents:")
        print(result)

    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
