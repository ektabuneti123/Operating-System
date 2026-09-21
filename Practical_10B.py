print("Name - Ekta Buneti");
print("Roll No - S078");


MAX_BLOCKS = 20

directory = {}
free_blocks = list(range(MAX_BLOCKS))


def create_file():
    name = input("Enter file name: ")
    data = input("Enter file data: ")

    if name in directory:
        print("File already exists.")
        return

    blocks_needed = max(1, (len(data) + 4) // 5)

    if blocks_needed > len(free_blocks):
        print("Not enough free blocks.")
        return

    blocks = free_blocks[:blocks_needed]
    del free_blocks[:blocks_needed]

    directory[name] = {
        "data": data,
        "blocks": blocks
    }

    print("File created successfully.")
    print("Allocated blocks:", blocks)


def read_file():
    name = input("Enter file name: ")

    if name not in directory:
        print("File not found.")
        return

    print("File data:", directory[name]["data"])
    print("Blocks:", directory[name]["blocks"])


def delete_file():
    name = input("Enter file name: ")

    if name not in directory:
        print("File not found.")
        return

    blocks = directory[name]["blocks"]
    free_blocks.extend(blocks)
    free_blocks.sort()

    del directory[name]

    print("File deleted successfully.")


def show_directory():
    if not directory:
        print("Directory is empty.")
        return

    print("\nDirectory:")
    for name, info in directory.items():
        print("File:", name)
        print("Blocks:", info["blocks"])


while True:
    print("\n--- SIMPLE FILE SYSTEM ---")
    print("1. Create File")
    print("2. Read File")
    print("3. Delete File")
    print("4. Show Directory")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_file()
    elif choice == "2":
        read_file()
    elif choice == "3":
        delete_file()
    elif choice == "4":
        show_directory()
    elif choice == "5":
        print("Program ended.")
        break
    else:
        print("Invalid choice.")
