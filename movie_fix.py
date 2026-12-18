
import json
import os

FILE = "movies.json"
movie = []


def load_m():
    global movie

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as file:
                movie = json.load(file)
        except (json.JSONDecodeError, OSError):
            movie = []


def save_m():
    with open(FILE, "w") as file:
        json.dump(movie, file, indent=4)

    print("Movies Saved!")


def add_m():
    name = input("Enter Movie Name: ").strip()

    if not name:
        print("Movie name cannot be empty!")
        return

    status = input("Watched? (yes/no): ").strip().lower()

    while status not in ["yes", "no"]:
        status = input("Enter yes or no: ").strip().lower()

    new_movie = {
        "name": name,
        "watched": status == "yes"
    }

    movie.append(new_movie)
    save_m()

    print(f"Movie Added: {name}")


def display_m():
    if not movie:
        print("No movies found!")
        return

    for m in movie:
        status = "Watched" if m["watched"] else "Not Watched"
        print(f"Name: {m['name']} | Status: {status}")


def search_m():
    name = input("Enter Movie Name: ").strip().lower()

    for m in movie:
        if m["name"].lower() == name:
            print("Movie Found!")
            print(m)
            return

    print("Movie Not Found!")


def update_m():
    name = input("Enter Movie Name: ").strip().lower()

    for m in movie:
        if m["name"].lower() == name:
            m["watched"] = True
            save_m()
            print("Movie Marked as Watched!")
            return

    print("Movie Not Found!")


def delete_m():
    name = input("Enter Movie Name: ").strip().lower()

    for m in movie:
        if m["name"].lower() == name:
            movie.remove(m)
            save_m()
            print("Movie Deleted!")
            return

    print("Movie Not Found!")


def movie_ui():
    while True:
        print("\n===== MOVIE WATCHLIST =====")
        print("1 - Add Movie")
        print("2 - Display Movies")
        print("3 - Search Movie")
        print("4 - Mark as Watched")
        print("5 - Delete Movie")
        print("6 - Exit")

        try:
            user = int(input("Choose Option: "))

            if user == 1:
                add_m()
            elif user == 2:
                display_m()
            elif user == 3:
                search_m()
            elif user == 4:
                update_m()
            elif user == 5:
                delete_m()
            elif user == 6:
                print("Goodbye!")
                break
            else:
                print("Invalid Option!")

        except ValueError:
            print("Enter a valid number!")


load_m()
movie_ui()
