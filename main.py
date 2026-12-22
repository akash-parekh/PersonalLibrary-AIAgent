def main():
    app_name = "Folio"
    reader_name = "Akash"
    total_books = 15
    completed_books = 5
    wishlist_books = 20
    average_rating = 4.5
    recommendations_eligible = completed_books >= 5

    remaining_books = total_books - completed_books
    completion_percentage = (completed_books / total_books * 100) if total_books > 0 else 0.00
    uncompleted_percentage = 100 - completion_percentage if total_books > 0 else 0.00
    empty_library_message = "" if total_books > 0 else "Your library is empty. Add your first book to get started."
    potential_reading_list = remaining_books + wishlist_books

    header_separator = "=" * 40
    section_separator = "-" * 40

    print(f"""{header_separator}
{app_name} - Personal Library Assistant
{header_separator}

Welcome, {reader_name}!

LIBRARY SUMMARY
{section_separator}
Total Books          : {total_books}
Completed Books      : {completed_books}
Remaining Books      : {remaining_books}
Wishlist Books       : {wishlist_books}

READING STATISTICS
{section_separator}
Completion Rate      : {completion_percentage:.2f}%
Uncompleted Rate     : {uncompleted_percentage:.2f}%
{empty_library_message}
Average Rating       : {average_rating}/5

READING OPPORTUNITIES
{section_separator}
Potential Reading List : {potential_reading_list}
Recommendations Eligible: {recommendations_eligible}

{header_separator}""")

    if recommendations_eligible:
        print("You are eligible for personalized recommendations.")
    else:
        print("Complete more books to unlock personalized recommendations.")

if __name__ == "__main__":
    main()
