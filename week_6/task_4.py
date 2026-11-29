
def search_books(file_path):
    print("Searching...")
    sections = ""
    books = "Books:\n"

    with open(file_path, 'r') as file:
        line = file.readline()
        while line:
            if line.startswith("Section:"):
                sections = sections + line
                section += "\n"
            else:
                books += line
                books += "\n"

    print("Done!")
    return f"{sections}\n\n{books}"

def save(file_path, str_data):
    print("Saving...")
    with open (file_path, 'w') as file:
        file.write(str_data)
    print("Done!")

def run_task_4():
    search_books("week_6/books.txt")
    return search_books
    data = run_task_4()
    save("week_6/books.txt", data)

if __name__ == "__main__":
    run_task_4()
