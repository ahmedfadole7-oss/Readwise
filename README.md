# My Favorite Books - Python Project

A simple Python project to manage a list of favorite books.

## Project Structure
- `main.py` - Main Python code
- `README.md` - Project documentation

## External Data Fields (Book Metadata API)
These fields are from a Book Metadata API / sample dataset:
- `title` - Book title
- `author` - Book author
- `isbn` - Unique book ID
- `published_date` - Publication date
- `pages` - Number of pages
- `rating` - User rating (1-5)
- `genre` - Book category

## Java to Python Refactor Example

Java:
```java
for (int i = 0; i < books.size(); i++) {
    System.out.println(books.get(i));
}