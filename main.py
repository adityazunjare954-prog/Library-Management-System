import json
import logging
from pathlib import Path

# Create logs folder
Path("logs").mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/library.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_books(file_path):
    """Load books from a JSON file."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            books = json.load(file)

        if not isinstance(books, list):
            raise ValueError("JSON must contain a list of books")

        logging.info("Books loaded successfully")
        return books

    except FileNotFoundError:
        logging.error("File not found: %s", file_path)
        return []

    except json.JSONDecodeError:
        logging.error("Invalid JSON format")
        return []

    except ValueError as error:
        logging.error("Invalid data: %s", error)
        return []


def filter_available_books(books):
    """Return only available books."""
    if not isinstance(books, list):
        logging.error("Invalid input: expected a list")
        return []

    filtered = [
        book for book in books
        if isinstance(book, dict)
        and book.get("available") is True
    ]

    logging.info("Available books filtered successfully")
    return filtered


def generate_summary(books):
    """Generate a library summary."""
    if not isinstance(books, list):
        logging.error("Invalid input for summary")
        return {}

    return {
        "total_books": len(books),
        "available_books": len(filter_available_books(books)),
        "unavailable_books": len(books) - len(filter_available_books(books))
    }


def save_summary(summary, output_path):
    """Save summary to a JSON file."""
    try:
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        with open(output, "w", encoding="utf-8") as file:
            json.dump(summary, file, indent=4)

        logging.info("Summary saved successfully")
        return True

    except OSError as error:
        logging.error("Could not save summary: %s", error)
        return False


def main():
    books = load_books("data/books.json")

    available = filter_available_books(books)
    summary = generate_summary(books)

    print("Available Books:")
    for book in available:
        print(book["title"])

    print("\nLibrary Summary:")
    print(summary)

    save_summary(summary, "data/library_summary.json")

    print("\nLibrary processing completed!")


if __name__ == "__main__":
    main()