# ReadWise - Personal Reading Analytics System
# نظام تحليل عادات القراءة

books = [
    {"title": "Atomic Habits", "author": "James Clear", "pages": 320, "rating": 5, "status": "Finished"},
    {"title": "Deep Work", "author": "Cal Newport", "pages": 304, "rating": 4, "status": "Finished"},
    {"title": "The Alchemist", "author": "Paulo Coelho", "pages": 208, "rating": 5, "status": "Reading"},
]

print("=== Welcome to ReadWise 📚 ===")
print("My Favorite Book: Atomic Habits")
print(f"Total Books: {len(books)}")

total_pages = sum(book["pages"] for book in books)
print(f"Total Pages: {total_pages}")

finished = [b for b in books if b["status"] == "Finished"]
print(f"Finished Books: {len(finished)}")

print("\n--- Your Books ---")
for book in books:
    print(book['title'])
