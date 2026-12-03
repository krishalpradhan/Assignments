# Book management system

def book_management():

# Create an empty book list
    books = []

# Repeat the program Continously (while Loop)
    while True:
        user_input = input("\n Enter a command (ADD, REMOVE, or SEARCH): ")

#Add a Book, command starts with Add and removes 4 characters from start, seperates title and author at 1st comma
        if user_input.startswith("ADD"):
            details = user_input[4:].split(",")

# Checks about two parts and strips away unnecessary spaces
            if len(details) == 2:
                title = details[0].strip()      # 0 gets part 1
                author = details[1].strip()     # 1 gets part 2

                found = False

# Checks and compares the title in lowercase inside the books list
                for book in books:
                    if book["title"].lower() == title.lower():
                        found = True

                if found:
                    print("Book already exists.")

                else:
                    books.append({"title": title, "author": author})    # Add title and author to the list
                    print("Book added successfully to the list.")

            else:
                print("Invalid Input. Please use ADD followed by the book title and author seperated with ,")

#Remove a Book, command starts with remove and removes 7 characters from start, strips extra spaces
        elif user_input.startswith("REMOVE"):
            title = user_input[7:].strip()
            
            found = False

# Checks and compares the title in lowercase inside the books list
            for book in books:
                if book["title"].lower() == title.lower():
                    books.remove(book)      #Removes matching book
                    found = True            # Confirms that book was found.
                    print("Book removed successfully from the list.")
                    break                   # Breaks the loop

                if not found:
                    print("Book cannot be found.")

#Search for a Book, command starts with search and removes 7 characters from start, strips extra spaces
        elif user_input.startswith("SEARCH"):
            title = user_input[7:].strip()
            
            found = False

# Checks and compares the title in lowercase inside the books list
            for book in books:
                if book["title"].lower() == title.lower():
                    print("Book found:", book["title"], "by", book["author"])       # Prints in Book found: .title. by .author. format
                    found = True

                if not found:
                    print("Book cannot be found.")
                    break

# Displays incorrect format error message
        else:
            print("Invalid Input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")

# Call the function
book_management()
