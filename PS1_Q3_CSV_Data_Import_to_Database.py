import csv
import sqlite3

# Example users.csv
#   name,email
#   Abhishek V,abhishek@example.com
#   Priya S,priya@example.com
#   Arjun K,arjun@example.com


def create_sample_csv(path="users.csv"):
    rows = [("Abhishek V", "abhishek@example.com"),
            ("Priya S", "priya@example.com"),
            ("Arjun K", "arjun@example.com")]
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "email"])
        w.writerows(rows)


def import_csv(path="users.csv", db="users.db"):
    con = sqlite3.connect(db)
    con.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)""")
    with open(path, newline="") as f:
        rows = [(r["name"].strip(), r["email"].strip().lower())
                for r in csv.DictReader(f) if r["email"].strip()]
    cur = con.executemany("INSERT OR IGNORE INTO users(name, email) VALUES (?, ?)", rows)
    con.commit()
    print(f"Inserted {cur.rowcount} rows")
    for row in con.execute("SELECT * FROM users"):
        print(row)
    con.close()


if __name__ == "__main__":
    create_sample_csv()
    import_csv()
