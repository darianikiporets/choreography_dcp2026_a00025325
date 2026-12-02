#imports and libraries
import sqlite3                      # SQLite database
import csv                          # CSV files
import pandas as pd                 # library for analysing tables
import matplotlib.pyplot as plt     # library for charts
from datetime import datetime       # used to check dates and to get today's date


#database

# connect to the database file; it is created if it does not exist
conn = sqlite3.connect("choreography.db")

# create the table only if it does not exist yet (IF NOT EXISTS)
conn.execute("""
    CREATE TABLE IF NOT EXISTS choreography (
        id integer primary key autoincrement,
        date text,
        duration_minutes integer,
        music text,
        music_genre text,
        location text,
        ideas_created integer,
        creativity_rating integer
    )
""")

# empty the table so rows are not duplicated every time the program runs
conn.execute("DELETE FROM choreography")


#row validation

def validate_row(row):
    #Check if a CSV row contains valid data.

    errors = []                     # collects the text of every problem found

    #check the date
    try:
        # parse the date as YYYY-MM-DD
        day = datetime.strptime(row["date"].strip(), "%Y-%m-%d")

        if day.date() > datetime.today().date():
            errors.append("Date cannot be in the future.")

    except (ValueError, AttributeError, TypeError):
        errors.append("Invalid date format.")

    #check the duration
    try:
        duration = int(row["duration_minutes"].strip())

        if duration <= 0:
            errors.append("Duration must be greater than 0.")

    except (ValueError, AttributeError, TypeError):
        duration = None
        errors.append("Duration must be an integer.")

    #check music
    music = row["music"].strip().lower()

    if music not in ["yes", "no"]:
        errors.append("Music must be yes or no.")

    #check the genre
    genre = row["music_genre"].strip()

    if not genre:
        errors.append("Music genre cannot be empty.")

    #check the location
    location = row["location"].strip()

    if not location:
        errors.append("Location cannot be empty.")

    #check the number of ideas
    try:
        ideas = int(row["ideas_created"].strip())

        if ideas < 0:
            errors.append("Ideas created cannot be negative.")

    except (ValueError, AttributeError, TypeError):
        ideas = None
        errors.append("Ideas created must be an integer.")

    #check the rating
    try:
        rating = int(row["creativity_rating"].strip())

        if rating < 0 or rating > 10:
            errors.append("Creativity rating must be between 0 and 10.")

    except (ValueError, AttributeError, TypeError):
        rating = None
        errors.append("Creativity rating must be an integer.")

    if errors:
        return None, errors

    # no errors: return cleaned values and an empty error list
    return (
        row["date"].strip(),
        duration,music,genre,location,ideas,rating), []

#loading csv into db
valid_rows = 0
invalid_rows = 0
skipped_rows = 0

#list of columns that must exist in every row
required_columns = ["date", "duration_minutes", "music","music_genre", "location","ideas_created", "creativity_rating"]

#open the CSV file
with open("choreography_project/choreography_data.csv",
newline="", encoding="utf-8") as f:

    reader = csv.DictReader(f)

    for row in reader:

        #check if any required column is missing
        if any(row.get(col) is None for col in required_columns):
            print("Invalid row: missing columns:", row)
            invalid_rows += 1
            continue

        #skip days when no choreography session happened
        if row["duration_minutes"].strip().lower() in ("", "none"):
            skipped_rows += 1
            continue

        # validate the row
        data, errors = validate_row(row)

        if errors:
            print("\nInvalid row:", row.get("date"))

            for error in errors:
                print("-", error)

            invalid_rows += 1
            continue

        #insert the checked row into the table
        conn.execute(
            "INSERT INTO choreography (date, duration_minutes, music, music_genre, "
            "location, ideas_created, creativity_rating) VALUES (?, ?, ?, ?, ?, ?, ?)",
            data
        )

        valid_rows += 1

conn.commit()

# final report of the loading step
print("\nDATA VALIDATION RESULTS")
print("-----------------------")
print("Valid rows:", valid_rows)
print("Invalid rows:", invalid_rows)
print("Skipped rows (no session):", skipped_rows)
print("Total processed:", valid_rows + invalid_rows + skipped_rows)


#sql quaries

#number of sessions per location
print("\n\nlocations at which i have choreographed different dances\nand how many of them i did at that locations: ")

for row in conn.execute(
    "SELECT location, COUNT(*) FROM choreography GROUP BY location"):
    print(row)

#per genre: number of sessions and average rating
print("\n\nmusic genre and rating of creativity of choreographies done")

for row in conn.execute(
    "SELECT music_genre, COUNT(*), round(AVG(creativity_rating),2) "
    "FROM choreography GROUP BY music_genre"):
    print(row)

#with and without music: number of sessions and average rating
print("\n\nmusic yes/no: sessions and average rating")

for row in conn.execute(
    "SELECT music, COUNT(*), round(AVG(creativity_rating),2) "
    "FROM choreography GROUP BY music"):
    print(row)

#best sessions: ratings of 8 or more
print("\n\nbest sessions")

for row in conn.execute(
    "SELECT date, location, creativity_rating FROM choreography "
    "WHERE creativity_rating >= 8 ORDER BY creativity_rating DESC"):
    print(row)

#average duration and average number of ideas per location
print("\n\naverage minutes and ideas per location")

for row in conn.execute(
    "SELECT location, round(AVG(duration_minutes),2), "
    "round(avg(ideas_created),2) FROM choreography GROUP BY location"):
    print(row)

#long sessions (2 hours or more), longest first
print("\n\nlong sessions")

for row in conn.execute(
    "SELECT date, duration_minutes, ideas_created FROM choreography "
    "WHERE duration_minutes >= 120 ORDER BY duration_minutes DESC"):
    print(row)


#pandas

# read the whole table from the database into df
df = pd.read_sql("SELECT * FROM choreography", conn)

print(df.head())
df.info()

print("average rating:", df["creativity_rating"].mean())
print("average duration:", df["duration_minutes"].mean())

print(df.groupby("location")["ideas_created"].mean())

print(df[df["duration_minutes"] > 100])

df["date"] = pd.to_datetime(df["date"])

#new column: ideas per hour
df["ideas_per_hour"] = df["ideas_created"] / df["duration_minutes"] * 60

#new column: name of the weekday taken from the date
df["weekday"] = df["date"].dt.day_name()

print(df[["date", "weekday", "ideas_per_hour"]].head())

print(df.groupby("weekday")["creativity_rating"].mean())
print(df.groupby("location")["ideas_per_hour"].mean())

#count how many sessions belong to each category
print("\nNumber of sessions by location:")
print(df["location"].value_counts())

print("\nNumber of sessions by music genre:")
print(df["music_genre"].value_counts())


def averages_by(df, column):
    #Average values for each group of the chosen column.

    return df.groupby(column)[
        ["ideas_created", "creativity_rating", "ideas_per_hour"]
    ].mean().round(2)


#print the group averages
print(averages_by(df, "location"))
print(averages_by(df, "music"))
print(averages_by(df, "music_genre"))


#adding session

def add_session():
    #Add a new choreography session to the CSV and database.

    print("\nADD A NEW CHOREOGRAPHY SESSION")

    #ask the user for each field and build a dictionary like a CSV row
    row = {
        "date": input("Date (YYYY-MM-DD): ").strip(),
        "duration_minutes": input("Duration in minutes: ").strip(),
        "music": input("Music (yes/no): ").strip().lower(),
        "music_genre": input("Music genre (type none if no music): ").strip().lower(),
        "location": input("Location: ").strip().lower(),
        "ideas_created": input("Ideas created: ").strip(),
        "creativity_rating": input("Creativity rating (0-10): ").strip()
    }

    #validate the new session
    data, errors = validate_row(row)

    if errors:
        print("\nSession was not added.")

        for error in errors:
            print("-", error)

        return

    #read the file first to see if its last line ends with a line break
    with open("choreography_project/choreography_data.csv",
              "r", encoding="utf-8") as f:

        content = f.read()

    needs_newline = content != "" and not content.endswith("\n")

    #append the session to the end of the CSV
    with open(
        "choreography_project/choreography_data.csv",
        "a",
        newline="",
        encoding="utf-8") as f:

        if needs_newline:
            f.write("\n")

        writer = csv.DictWriter(f, fieldnames=[
            "date", "duration_minutes", "music",
            "music_genre", "location",
            "ideas_created", "creativity_rating"
        ], lineterminator="\n")

        writer.writerow(row)

    #insert the session into the database
    conn.execute("""
        INSERT INTO choreography (
            date, duration_minutes, music,
            music_genre, location,
            ideas_created, creativity_rating
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()

    print("\nSession added successfully!")


#deleting session

def delete_session():
    #Delete a choreography session from CSV and SQLite.

    print("\nDELETE A CHOREOGRAPHY SESSION")

    #read all sessions from the database
    sessions = pd.read_sql("""SELECT * FROM choreography ORDER BY date""", conn)

    print(sessions.to_string(index=False))

    try:
        session_id = int(input("\nEnter the ID of the session to delete: "))

    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    #look up the row
    result = conn.execute(
        "SELECT * FROM choreography WHERE id = ?",
        (session_id,)
    ).fetchone()

    if result is None:
        print("Session not found.")
        return

    #ask the user to confirm the deletion
    confirm = input(
        f"Are you sure you want to delete session {session_id}? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Deletion cancelled.")
        return

    #read the csv with every value as text
    df_csv = pd.read_csv(
        "choreography_project/choreography_data.csv",
        dtype=str,
        keep_default_na=False
    ).fillna("")

    #mask: True where the csv row matches the deleted row
    same_row = (
        (df_csv["date"].str.strip() == result[1]) &
        (df_csv["duration_minutes"].str.strip() == str(result[2])) &
        (df_csv["music"].str.strip() == result[3]) &
        (df_csv["music_genre"].str.strip() == result[4]) &
        (df_csv["location"].str.strip() == (result[5] or "")) &
        (df_csv["ideas_created"].str.strip() == str(result[6])) &
        (df_csv["creativity_rating"].str.strip() == str(result[7]))
    )

    matching_rows = df_csv.index[same_row]

    if len(matching_rows) == 0:
        print("Matching csv row not found.")
        return

    #delete only the first matching row
    df_csv = df_csv.drop(matching_rows[0])

    #overwrite the CSV without the deleted row
    df_csv.to_csv(
        "choreography_project/choreography_data.csv",
        index=False
    )

    #delete the row from the database
    conn.execute(
        "DELETE FROM choreography WHERE id = ?",
        (session_id,)
    )

    conn.commit()

    print("Session deleted successfully!")


#menu

while True:

    print("\nMENU\n")
    print("1. Average rating and duration")
    print("2. Sessions")
    print("3. Show averages by:")
    print("4. Show graph...")
    print("5. Add a new session")
    print("6. Delete a session")
    print("7. Exit")

    choice = input("Choose: ").strip()

    #averages
    if choice == "1":

        print("Average rating:", round(df["creativity_rating"].mean(), 2))
        print("Average duration:", round(df["duration_minutes"].mean(), 1), "minutes")

    #sessions on a date
    elif choice == "2":

        day = input("Date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(day, "%Y-%m-%d")

            result = df[df["date"].dt.strftime("%Y-%m-%d") == day]

            if result.empty:
                print("No session found for that date.")
            else:
                print(result)

        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")

    #averages by group
    elif choice == "3":

        column = input(
            "Group by (location / music / music_genre): ").strip().lower()

        if column in ["location", "music", "music_genre"]:
            print(averages_by(df, column))

        else:
            print("Please type location, music or music_genre.")

    #choose a chart
    elif choice == "4":

        print("\n1. Average rating by genre")
        print("2. Ideas over time")
        print("3. Average ideas by weekday")
        print("4. Distribution of creativity ratings")
        print("5. Ideas and creativity rating")
        print("6. Compare genres")

        graph = input("Which graph: ").strip()

        #chart 1:average creativity rating by genre
        if graph == "1":

            plt.figure(figsize=(8, 5))

            df.groupby("music_genre")["creativity_rating"].mean().plot(kind="bar", color="purple")

            plt.title("Average creativity rating by genre")
            plt.xlabel("Genre")
            plt.ylabel("Rating (0-10)")
            plt.xticks(rotation=30, ha="right")

            plt.tight_layout()
            plt.savefig("choreography_project/chart_genre.png")
            plt.show()

        #chart 2:ideas over time
        elif graph == "2":

            plt.figure(figsize=(10, 5))

            plt.plot(df["date"],df["ideas_created"],marker="o",color="purple")

            plt.title("Ideas created per session over time")
            plt.xlabel("Date")
            plt.ylabel("Number of ideas")
            plt.xticks(rotation=30, ha="right")

            plt.tight_layout()
            plt.savefig("choreography_project/chart_time.png")
            plt.show()

        #chart 3:average ideas by weekday
        elif graph == "3":

            order = ["Monday", "Tuesday", "Wednesday","Thursday", "Friday", "Saturday", "Sunday"]

            by_day = df.groupby("weekday")["ideas_created"].mean().reindex(order)

            plt.figure(figsize=(9, 5))

            plt.bar(by_day.index, by_day.values, color="purple")

            plt.title("Average ideas created per session by weekday")
            plt.xlabel("Day of the week")
            plt.ylabel("Average number of ideas")
            plt.xticks(rotation=30, ha="right")

            plt.tight_layout()
            plt.savefig("choreography_project/chart_weekday.png")
            plt.show()

        #chart 4:histogram of creativity ratings
        elif graph == "4":

            plt.figure(figsize=(7, 5))

            plt.hist(df["creativity_rating"],bins=range(0, 12),edgecolor="black",color="purple")

            plt.title("Distribution of creativity ratings")
            plt.xlabel("Creativity rating (0-10)")
            plt.ylabel("Number of sessions")

            plt.tight_layout()
            plt.savefig("choreography_project/chart_rating.png")
            plt.show()

        #chart 5:scatter plot
        elif graph == "5":

            plt.figure(figsize=(8, 5))

            plt.scatter(df["ideas_created"],df["creativity_rating"],s=30,alpha=0.5,color="purple")

            plt.title("Ideas created and their creativity rating")
            plt.xlabel("Number of ideas")
            plt.ylabel("Creativity rating (0-10)")

            plt.tight_layout()
            plt.savefig("choreography_project/chart_scatter.png")
            plt.show()

        #chart 6:two charts side by side
        elif graph == "6":

            counts = df["music_genre"].value_counts()

            avg = df.groupby("music_genre")["creativity_rating"].mean()
            avg = avg.sort_values(ascending=False)

            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

            #left chart:number of sessions
            ax1.bar(counts.index, counts.values)
            ax1.set_title("Number of sessions")
            ax1.set_xlabel("Genre")
            ax1.set_ylabel("Number of sessions")
            ax1.tick_params(axis="x", labelrotation=45)

            #right chart:average creativity rating
            ax2.bar(avg.index, avg.values, color="orange")
            ax2.set_title("Average creativity rating")
            ax2.set_xlabel("Genre")
            ax2.set_ylabel("Average rating")
            ax2.tick_params(axis="x", labelrotation=45)

            plt.tight_layout()
            plt.savefig("choreography_project/chart_comparison.png")
            plt.show()

        else:
            print("Please type a number from 1 to 6.")

    #option 5:add a session
    elif choice == "5":

        add_session()

        #reload the table so the new row appears in df
        df = pd.read_sql("SELECT * FROM choreography", conn)

        df["date"] = pd.to_datetime(df["date"])
        df["ideas_per_hour"] = df["ideas_created"] / df["duration_minutes"] * 60
        df["weekday"] = df["date"].dt.day_name()

    #option 6:delete a session
    elif choice == "6":

        delete_session()

        #reload the table after deletion
        df = pd.read_sql("SELECT * FROM choreography", conn)
        df["date"] = pd.to_datetime(df["date"])
        df["ideas_per_hour"] = df["ideas_created"] / df["duration_minutes"] * 60
        df["weekday"] = df["date"].dt.day_name()

    # option 7: exit
    elif choice == "7":

        break

    else:

        print("Please type a number from 1 to 7.")
conn.close()