import csv
import os

name = "Matt Lingenfelter"

# Part 1: Loading Data from a CSV File
def load_books():
    books = []
    try:
        # Open books.csv located next to this script so the file is found
        base_dir = os.path.dirname(__file__)
        csv_path = os.path.join(base_dir, "books.csv")
        with open(csv_path, "r", newline="") as file:
            reader = csv.reader(file)
            # skip header
            try:
                next(reader)
            except StopIteration:
                return books

            for row in reader:
                if not row:
                    continue
                if len(row) < 6:
                    continue

                book = {
                    "id": row[0],
                    "title": row[1],
                    "author": row[2],
                    "genre": row[3],
                    "year": row[4],
                    "pages": row[5],
                }
                books.append(book)

    except FileNotFoundError:
        print("books.csv not found.")
    return books


# Part 2: Listing Books
def list_books(books):
    if not books:
        print("No books found.")
        return

    for b in books:
        print(f"{b['id']}: {b['title']} by {b['author']} "
              f"({b['genre']}, {b['year']} – {b['pages']} pages)")


# Part 3: Searching Books
def search_books(books, search_term):
    term = search_term.lower()
    results = []

    for b in books:
        if (term in b.get("id", "").lower() or
            term in b.get("title", "").lower() or
            term in b.get("author", "").lower() or
            term in b.get("genre", "").lower() or
            term in b.get("year", "").lower()):
            results.append(b)

    # Show how many results were found, then list them
    if results:
        print(f"Found {len(results)} book(s) matching '{search_term}'.\n")
    else:
        print(f"No books found matching '{search_term}'.\n")

    list_books(results)


def quit_app():
    print("Goodbye!")
    exit()


def main():
    print(f"--- Book Manager | {name} ---\n")
    books = load_books()
    print(f"Loaded {len(books)} books.\n")

    while True:
        # accept upper/lower and surrounding whitespace
        action = input("(l)ist books, (s)earch books, (q)uit: ").strip().lower()

        if action == "l":
            list_books(books)
        elif action == "s":
            search = input("Enter a search term: ")
            search_books(books, search)
        elif action == "q":
            quit_app()
        else:
            print("Invalid option, try again.\n")


if __name__ == "__main__":
    main()
