from weather import get_weather

while True:
    print("\n===== WEATHER APP =====")
    print("1. Get Current Weather")
    print("2. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        city = input("Enter City: ")
        get_weather(city)

    elif choice == "2":
        print("Thank You For Using Weather App!")
        break

    else:
        print("Invalid Choice! Please try again.")
