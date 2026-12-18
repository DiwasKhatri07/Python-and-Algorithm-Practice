'''
## Python Challenge: Movie Watchlist

Goal: Create a program to manage your favourite movies.

**Features:**

1. Add movie
2. Display movies
3. Search movie
4. Mark as watched
5. Delete movie
6. Save movies in `.txt`

**Data Structure:**

```
movies = [    {"name": "Avengers", "watched": False}]
```

**Functions:**

```
def add_movie(): passdef display_movies(): passdef search_movie(): passdef mark_watched(): passdef delete_movie(): passdef save_movies(): pass
```

**Hints:**

| Task    | Hint       |
| ------- | ---------- |
| Add     | `append()` |
| Display | `for` loop |
| Search  | `.lower()` |
| Update  | Dictionary |
| Delete  | `remove()` |
| Save    | `open()`   |

**Build order:** Add → Display → Search → Update → Delete → Save.

**Concepts:** Lists, dictionaries, functions, loops, file handling.

'''


import json
import os 

FILE = "movies.json"

movie = []

# add - add_m
# display - display_m
# search - search_m
# update - update_m
# delete - delete_m
# save - save_m
# load - load_m

def load_m():
    global movie
    if os.path.exists(FILE):
        try:
            with open(FILE , "r") as file:
                movie = json.load(file)
        except (json.JSONDecodeError , OSError):
            movie = []


def save_m():
    with open(FILE , "w") as file:
        json.dump(movie , file, indent=4)

    print("Movie Saved")

def add_m():
    try:
        name = input("Enter Your Movie Name - ")

        status = input("Now Enter The Status You watched or what ? (yes/no) - ")

        if status == "yes":
            a = print("Your Status is Watched")
        else:
            b = print("NOT Watched ")
        
        new_movie = {
            "name" : name,
            "status" : a
        }

        movie.append(new_movie)
        save_m()

        print(f"Movie Added : {name} - {status}")

    except ValueError:
        print("Duhh")

def display_m():
    if not movie:
        print("No movies")
        return


    for m in movie:
        print(f"Name : {m['name']}")
        print(f"Status : {m['status']}")

def search_m():
    name = input("Enter Your Movie Name - ").strip().lower()


    for m in movie:
        if m["name"].lower() == name:
            print("Movie Found")
            print(m)
            return

    print("Not found LIL :d")

def delete_m():
    name = input("Enter Name To Delete : ").strip().lower()
    for m in movie:
        if m["name"].lower() == name:
            movie.remove(m)
            save_m()
            print("Movie deleted successfully!")
            return

    print("Name not found!")

def movie_ui():
    while True:
        print("1 - Add Movie ")
        print("2 - Display All Saved Movie")
        print("3 - Search By Name")
        print("4 - Delete Movie")
        print("5 - Exit")


        try:
            user = int(input("Enter Which Options You Want - "))

            if user == 1:
                add_m()
            elif user == 2:
                display_m()
            elif user == 3:
                search_b()
            elif user == 4:
                delete_m()
            elif user == 5:
                print("Nice ::::")
                break
            else:
                print("MKB AAG")
        except ValueError:
            print("Enter a valid number!")

load_m()
movie_ui()

# this is my aall capacity