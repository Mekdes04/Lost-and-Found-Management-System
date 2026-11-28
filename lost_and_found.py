# ==================================================
# LOST AND FOUND MANAGEMENT SYSTEM
# BTEC PYTHON INDIVIDUAL PROJECT
# ==================================================

# Lists to store lost and found items
lost_items = []
found_items = []

# Shared ID counter for all registered items
next_item_id = 1


# ==================================================
# DISPLAY ITEM DETAILS
# ==================================================

def display_item(item, person_type):

    print("\n--------------------------------------")
    print("Item ID:", item[0])
    print("Item Name:", item[1])
    print("Category:", item[2])
    print("Description:", item[3])
    print("Location:", item[4])
    print(person_type + ":", item[5])
    print("Status:", item[6])
    print("--------------------------------------")


# ==================================================
# 1. REPORT A LOST ITEM
# ==================================================

def report_lost_item():

    global next_item_id

    print("\n========== REPORT A LOST ITEM ==========")

    name = input("Enter the item name: ").strip()
    category = input("Enter the item category: ").strip()
    description = input("Describe the item: ").strip()
    location = input("Where did you lose the item? ").strip()
    owner = input("Enter your name: ").strip()

    if name == "" or category == "" or description == "" or location == "" or owner == "":

        print("\nError: All fields are required.")

    else:

        item = [
            next_item_id,
            name,
            category,
            description,
            location,
            owner,
            "Lost"
        ]

        lost_items.append(item)

        print("\nLost item reported successfully!")
        print("Your Item ID is:", next_item_id)

        next_item_id += 1


# ==================================================
# 2. REGISTER A FOUND ITEM
# ==================================================

def register_found_item():

    global next_item_id

    print("\n========== REGISTER A FOUND ITEM ==========")

    name = input("Enter the item name: ").strip()
    category = input("Enter the item category: ").strip()
    description = input("Describe the item: ").strip()
    location = input("Where did you find the item? ").strip()
    finder = input("Enter your name: ").strip()

    if name == "" or category == "" or description == "" or location == "" or finder == "":

        print("\nError: All fields are required.")

    else:

        item = [
            next_item_id,
            name,
            category,
            description,
            location,
            finder,
            "Found"
        ]

        found_items.append(item)

        print("\nFound item registered successfully!")
        print("The Item ID is:", next_item_id)

        next_item_id += 1


# ==================================================
# 3. SEARCH FOR AN ITEM
# ==================================================

def search_item():

    print("\n========== SEARCH FOR AN ITEM ==========")

    keyword = input(
        "Enter item name, category, description, or location: "
    ).strip().lower()

    if keyword == "":

        print("Error: Please enter a search keyword.")
        return

    found_match = False

    print("\n========== SEARCH RESULTS ==========")

    for item in lost_items:

        if (keyword in item[1].lower()
                or keyword in item[2].lower()
                or keyword in item[3].lower()
                or keyword in item[4].lower()):

            display_item(item, "Owner")
            found_match = True

    for item in found_items:

        if (keyword in item[1].lower()
                or keyword in item[2].lower()
                or keyword in item[3].lower()
                or keyword in item[4].lower()):

            display_item(item, "Finder")
            found_match = True

    if found_match == False:

        print("No matching items were found.")


# ==================================================
# 4. VIEW ALL LOST ITEMS
# ==================================================

def view_lost_items():

    print("\n========== ALL LOST ITEMS ==========")

    if len(lost_items) == 0:

        print("There are currently no reported lost items.")

    else:

        for item in lost_items:

            display_item(item, "Owner")


# ==================================================
# 5. VIEW ALL FOUND ITEMS
# ==================================================

def view_found_items():

    print("\n========== ALL FOUND ITEMS ==========")

    if len(found_items) == 0:

        print("There are currently no registered found items.")

    else:

        for item in found_items:

            display_item(item, "Finder")


# ==================================================
# 6. CHECK ITEM STATUS
# ==================================================

def check_item_status():

    print("\n========== CHECK ITEM STATUS ==========")

    item_id = input("Enter the Item ID: ").strip()

    if item_id == "":

        print("Error: Please enter an Item ID.")
        return

    item_found = False

    for item in lost_items:

        if str(item[0]) == item_id:

            display_item(item, "Owner")
            item_found = True

    for item in found_items:

        if str(item[0]) == item_id:

            display_item(item, "Finder")
            item_found = True

    if item_found == False:

        print("No item was found with that ID.")


# ==================================================
# 7. CLAIM A FOUND ITEM
# ==================================================

def claim_found_item():

    print("\n========== CLAIM A FOUND ITEM ==========")

    item_id = input("Enter the Item ID of the item you want to claim: ").strip()

    if item_id == "":

        print("Error: Please enter an Item ID.")
        return

    item_found = False

    for item in found_items:

        if str(item[0]) == item_id:

            item_found = True

            display_item(item, "Finder")

            if item[6] == "Claimed":

                print("This item has already been claimed.")

            else:

                claimant = input("Enter your name: ").strip()

                if claimant == "":

                    print("Error: Your name is required.")

                else:

                    confirmation = input(
                        "Can you confirm that this item belongs to you? (yes/no): "
                    ).strip().lower()

                    if confirmation == "yes":

                        item[6] = "Claimed"

                        print("\nItem successfully claimed!")
                        print("Claimed by:", claimant)

                    elif confirmation == "no":

                        print("Claim cancelled. Ownership was not confirmed.")

                    else:

                        print("Invalid response. Please enter yes or no.")

    if item_found == False:

        print("No found item was registered with that ID.")


# ==================================================
# 8. VIEW SYSTEM STATISTICS
# ==================================================

def view_statistics():

    print("\n========== SYSTEM STATISTICS ==========")

    total_lost = len(lost_items)
    total_found = len(found_items)

    total_claimed = 0

    for item in found_items:

        if item[6] == "Claimed":

            total_claimed += 1

    total_items = total_lost + total_found

    print("Total Lost Items:", total_lost)
    print("Total Found Items:", total_found)
    print("Total Registered Items:", total_items)
    print("Total Claimed Items:", total_claimed)

    if total_found > 0:

        claim_percentage = (total_claimed / total_found) * 100

        print("Claim Percentage:", round(claim_percentage, 2), "%")

    else:

        print("Claim Percentage: 0%")


# ==================================================
# MAIN MENU
# ==================================================

def main():

    while True:

        print("\n==============================================")
        print("       LOST AND FOUND MANAGEMENT SYSTEM")
        print("==============================================")

        print("1. Report a Lost Item")
        print("2. Register a Found Item")
        print("3. Search for an Item")
        print("4. View All Lost Items")
        print("5. View All Found Items")
        print("6. Check Item Status")
        print("7. Claim a Found Item")
        print("8. View System Statistics")
        print("9. Exit")

        print("==============================================")

        choice = input("Enter your choice (1-9): ").strip()

        match choice:

            case "1":
                report_lost_item()

            case "2":
                register_found_item()

            case "3":
                search_item()

            case "4":
                view_lost_items()

            case "5":
                view_found_items()

            case "6":
                check_item_status()

            case "7":
                claim_found_item()

            case "8":
                view_statistics()

            case "9":

                print("\nThank you for using the Lost and Found Management System!")
                print("Goodbye!")

                break

            case _:

                print("\nInvalid choice. Please select a number between 1 and 9.")


# ==================================================
# START THE PROGRAM
# ==================================================

main()