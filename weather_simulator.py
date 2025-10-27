# Import necessary modules
import os          # Provides functions for interacting with the operating system (e.g., checking if a file exists)
import random      # Provides functions to generate random numbers or make random selections

# Define a function to save weather data to a log file
def save_log(city, weather, temperature):
    # Open (or create) a file named 'log.txt' in append mode ('a')
    # 'encoding="utf-8"' ensures proper handling of special characters
    with open("log.txt", "a", encoding="utf-8") as f:
        # Write the city name, weather, and temperature to the file
        f.write(f"{city}: {weather}, temperature {temperature}°C\n")

# Define a function to display saved weather data
def show_log():
    # Print a title header for the weather log section
    print("\n📜 Weather Simulation Log")
    print("=" * 30)

    # Check whether the file 'log.txt' exists in the directory
    if os.path.exists("log.txt"):
        # If it exists, open the file in read mode ('r')
        with open("log.txt", "r", encoding="utf-8") as f:
            # Read all the file content and remove unnecessary whitespace
            content = f.read().strip()

            # If the file is not empty, print its contents
            if content:
                print(content)
            # If the file is empty, show a message
            else:
                print("No data found in log file.")
    # If the file does not exist, show a message
    else:
        print("No log file found.")

# Define a function to simulate the weather for a given city
def check_weather():
    # Ask the user to enter a city name
    # The capitalize() method makes sure the first letter is uppercase
    city = input("Enter city name: ").capitalize()

    # Create a list of possible weather conditions
    weather_options = ["Sunny", "Rainy", "Cloudy", "Windy", "Stormy"]

    # Randomly select one of the weather conditions from the list
    weather = random.choice(weather_options)

    # Generate a random temperature between 18°C and 35°C
    # round(..., 1) rounds the number to one decimal place
    temperature = round(random.uniform(18, 35), 1)

    # Display the simulated weather and temperature to the user
    print(f"{city}: {weather}, temperature {temperature}°C")

    # Save this result to the log file using the save_log() function
    save_log(city, weather, temperature)

# Start an infinite loop to show the main menu repeatedly
while True:
    # Display the program title and menu options
    print("\n🌤️ WEATHER SIMULATOR")
    print("=" * 30)
    print("1️⃣ Check city weather")
    print("2️⃣ View weather log")
    print("3️⃣ Exit")

    # Ask the user to choose an option from the menu
    choice = input("Select a menu (1/2/3): ")

    # If the user chooses 1, run the weather simulation
    if choice == "1":
        check_weather()

    # If the user chooses 2, show the saved weather log
    elif choice == "2":
        show_log()

    # If the user chooses 3, display exit message and break the loop
    elif choice == "3":
        print("Exiting program. Goodbye!")
        break

    # If the user enters an invalid option, show an error message
    else:
        print("Invalid choice. Please try again.")
