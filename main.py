from lexer import tokenize
from parser import *
from semantic_analyzer import analyze

while True:

    print("\n===== PYTHON SYNTAX PARSER =====")
    print("1. Variable Declaration")
    print("2. If Statement")
    print("3. For Loop")
    print("4. While Loop")
    print("5. Function Declaration")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "6":
        print("Exiting...")
        break

    statement = input("Enter statement: ")

    tokens = tokenize(statement)

    if choice == "1":
        result = parse_variable(statement)
        print(analyze(result))

    elif choice == "2":
        result = parse_if(statement)
        print(analyze(result))

    elif choice == "3":
        result = parse_for(statement)
        print(analyze(result))

    elif choice == "4":
        result = parse_while(statement)
        print(analyze(result))

    elif choice == "5":
        result = parse_function(statement)
        print(analyze(result))

    else:
        print("Invalid Choice")