import requests

def show_topic(topic):
    """Displays basic scientific information based on the chosen topic."""
    if topic == "radiation":
        return "Space radiation consists of high-energy particles that can alter biological molecules."
    elif topic == "dna":
        return "DNA stores genetic information. Radiation can damage its structure and cause copying errors."
    elif topic == "mutations":
        return "Mutations are changes in DNA that can be harmful, neutral, or beneficial for evolution."
    else:
        return "Topic not recognized. Use: radiation, dna, or mutations."

def load_asteroids():
    """Fetches NASA's NEO API and displays near-Earth asteroids."""
    api_key = "DEMO_KEY"  # 🔑 Replace with your own API key from https://api.nasa.gov
    url = f"https://api.nasa.gov/neo/rest/v1/feed?api_key={api_key}"

    print("🔭 Loading asteroid data from NASA...")

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise error if response is not 200
        data = response.json()

        # Get the list of asteroids (only the first available day)
        first_date = list(data["near_earth_objects"].keys())[0]
        asteroids = data["near_earth_objects"][first_date]

        print(f"\n📅 Date: {first_date}")
        print(f"☄️ {len(asteroids)} near-Earth asteroids detected:\n")

        # Show the first 5 asteroids
        for asteroid in asteroids[:5]:
            name = asteroid["name"]
            diameter = asteroid["estimated_diameter"]["meters"]["estimated_diameter_max"]
            velocity = asteroid["close_approach_data"][0]["relative_velocity"]["kilometers_per_hour"]
            distance = asteroid["close_approach_data"][0]["miss_distance"]["lunar"]

            print(f"🪐 {name}")
            print(f"   ▫️ Estimated diameter: {diameter:.2f} m")
            print(f"   ▫️ Velocity: {float(velocity):.2f} km/h")
            print(f"   ▫️ Distance: {float(distance):.2f} lunar distances\n")

    except requests.exceptions.RequestException as e:
        print("❌ Error connecting to NASA API:", e)

def main():
    print("=== 🌌 NASA NEO Asteroid Monitor ===")
    print("Options:")
    print("1. Information about radiation")
    print("2. Information about DNA")
    print("3. Information about mutations")
    print("4. Check near-Earth asteroids (NASA sample data)")
    print("0. Exit\n")

    while True:
        choice = input("👉 Choose an option: ")

        if choice == "1":
            print(show_topic("radiation"))
        elif choice == "2":
            print(show_topic("dna"))
        elif choice == "3":
            print(show_topic("mutations"))
        elif choice == "4":
            load_asteroids()
        elif choice == "0":
            print("👋 Exiting the program...")
            break
        else:
            print("❗ Invalid option. Try again.")

if __name__ == "__main__":
    main()

