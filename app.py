import matplotlib.pyplot as plt
from load_data import load_data

all_data = load_data()


def show_countries():
    """Listing the countries alphabetically"""
    countries = set(country["COUNTRY"] for country in all_data["data"])
    sorted_countries = sorted(countries)
    for country in sorted_countries:
        print(country)


def help_menu():
    """Helping menu when the user types help"""
    print("Available command:")
    print("help")
    print("show_countries")
    print("top_countries <num_countries>")
    print("ship_type")
    print("search_ship")
    print("speed_histogram")
    print("draw_map")
    print()


def top_countries(num):
    """Printing the countries and most ships"""
    country_counts = {}
    for ship in all_data["data"]:
        country = ship.get("COUNTRY")
        if country:
            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1
    sorted_countries = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)
    for i, (country, count) in enumerate(sorted_countries[:num], start=1):
        print(f"{i} {country} - {count}")


def ships_by_type():
    """Counts and prints the number of ships grouped by their type."""
    ship_type_count = {}

    for ship in all_data["data"]:
        ship_type = ship.get("TYPE_SUMMARY")
        if ship_type:
            if ship_type in ship_type_count:
                ship_type_count[ship_type] += 1
            else:
                ship_type_count[ship_type] = 1
    for ship, count in ship_type_count.items():
        print(f"{ship} - {count}")


def search_ship():
    """Search for ships by name (case-insensitive partial match)."""
    name = input("Enter the name of the ship you want to search for: ").strip().lower()
    if not name:
        print("Please enter a valid ship name.")
        return
    found = False
    for ship in all_data["data"]:
        ship_name = ship.get("SHIPNAME", "").lower()
        if name in ship_name:
            print(f"{ship['SHIPNAME']}")
            found = True
    if not found:
        print("No ships found matching that name.")


def draw_map():
    """Plots the locations of all ships on a scatter plot and saves it as 'ships_map.png'"""
    lats = []
    lon = []

    for data in all_data["data"]:
        try:
            lats_float = float(data.get("LAT"))
            lon_float = float(data.get("LON"))
            lats.append(lats_float)
            lon.append(lon_float)
        except (TypeError, ValueError):
            continue
    if not lats or not lon:
        print("No valid locations found")
        return
    plt.figure(figsize=(12, 6))
    plt.scatter(lon, lats, s=10, c="blue", marker="o")
    plt.title("Ship Locations")
    plt.xlabel("Longtitude")
    plt.ylabel("Latitude")
    plt.grid(True)
    plt.savefig("ships_map.png")
    plt.close()
    print("Map saved as 'ships_map.png'")


def speed_histogram():
    """Creates a histogram of ship speeds and saves it as 'speed_histogram.png'."""
    speed = []
    for ship in all_data["data"]:
        speed_str = ship.get("SPEED")
        try:
            speed_float = float(speed_str)
            if speed_float >= 0:
                speed.append(speed_float)
        except (ValueError, TypeError):
            continue
    if not speed:
        print("No valid data found")
        return
    plt.figure(figsize=(10, 6))
    plt.hist(speed, bins=20, color="skyblue", edgecolor="black")
    plt.title("Histogram of Ship Speeds")
    plt.xlabel("Speeds (knots)")
    plt.ylabel("Number of ships")
    plt.grid(True)
    plt.savefig("speed_histogram.png")
    plt.close()

    print("Histogram saved as 'speed_histogram.png'")


def dispatch_help(args):
    """Handles the 'help' command. Displays the list of available commands."""
    help_menu()


def dispatch_show_countries(args):
    """Handles the 'show_countries' command. Lists all countries alphabetically."""
    show_countries()


def dispatch_top_countries(args):
    """
    Handles the 'top_countries <num>' command.
    Displays the top N countries with the most ships.
    Expects one argument: the number of countries to display.
    """
    try:
        num = int(args[0])
        top_countries(num)
    except ValueError:
        print("Please provide a number")


def dispatch_search_ship(args):
    """Handles the 'search_ship' command. Displays ships matching a name."""
    search_ship()


def dispatch_ship_type(args):
    """Handles the ships_by_type command. Displays the number of the ships."""
    ships_by_type()


def dispatch_speed_histogram(args):
    """Handles the 'speed_histogram' command. Displays the speed of the ships into to a file."""
    speed_histogram()


def dispatch_draw_map(args):
    """Handles 'draw_map' command. Draws ships on a map and saves it."""
    draw_map()


dispatcher = {
    "help": dispatch_help,
    "show_countries": dispatch_show_countries,
    "top_countries": dispatch_top_countries,
    "ship_type": dispatch_ship_type,
    "search_ship": dispatch_search_ship,
    "speed_histogram": dispatch_speed_histogram,
    "draw_map": dispatch_draw_map,
}


def main():
    """The main function to run the ships"""
    print("Welcome to the Ships CLI! Enter 'help' to view available commands.")
    while True:
        command = input().strip()
        if not command:
            continue
        parts = command.split()
        cmd = parts[0]
        args = parts[1:]
        if cmd in dispatcher:
            dispatcher[cmd](args)
        else:
            print(f"Unknow command {cmd}")


if __name__ == "__main__":
    main()
