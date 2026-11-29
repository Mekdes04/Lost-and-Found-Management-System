from fastapi import FastAPI

app = FastAPI(title="Lost and Found Management System")

# In-memory storage
users = []
items = []

next_item_id = 1


# HELPER FUNCTION: Find a user
def find_user(name):
    for user in users:
        if user["name"].lower() == name.lower():
            return user
    return None


# HELPER FUNCTION: Find an item
def find_item(item_id):
    for item in items:
        if item["item_id"] == item_id:
            return item
    return None


# HELPER FUNCTION: Validate text fields
def validate_fields(data, fields):
    for field in fields:
        if field not in data:
            return field + " is required"

        if not isinstance(data[field], str):
            return field + " must be text"

        if data[field].strip() == "":
            return field + " cannot be empty"

    return None


# HOME
@app.get("/")
def home():
    return {
        "message": "Welcome to the Lost and Found Management System",
        "status": "API is running successfully"
    }


# ==========================================
# ACCOUNT MANAGEMENT
# ==========================================

# FEATURE 1: Create Account
@app.post("/create-account")
def create_account(account: dict):

    error = validate_fields(
        account,
        ["name", "password", "secret_word"]
    )

    if error:
        return {"error": error}

    name = account["name"].strip()
    password = account["password"]
    secret_word = account["secret_word"]

    if len(password) < 6:
        return {"error": "Password must contain at least 6 characters"}

    if find_user(name):
        return {"error": "This account already exists"}

    new_user = {
        "name": name,
        "password": password,
        "secret_word": secret_word
    }

    users.append(new_user)

    return {"message": "Account created successfully"}


# FEATURE 2: Login
@app.post("/login")
def login(account: dict):

    error = validate_fields(account, ["name", "password"])

    if error:
        return {"error": error}

    user = find_user(account["name"].strip())

    if not user:
        return {"error": "Account name not found"}

    if user["password"] != account["password"]:
        return {"error": "Incorrect password"}

    return {"message": "Login successful"}


# FEATURE 3: Forgot Password
@app.post("/forgot-password")
def forgot_password(account: dict):

    error = validate_fields(
        account,
        ["name", "secret_word"]
    )

    if error:
        return {"error": error}

    user = find_user(account["name"].strip())

    if not user:
        return {"error": "Account name not found"}

    if user["secret_word"] != account["secret_word"]:
        return {"error": "Incorrect secret word"}

    return {
        "message": "Identity verified. You can reset your password."
    }


# FEATURE 4: Reset Password
@app.put("/reset-password")
def reset_password(account: dict):

    error = validate_fields(
        account,
        ["name", "secret_word", "new_password"]
    )

    if error:
        return {"error": error}

    user = find_user(account["name"].strip())

    if not user:
        return {"error": "Account name not found"}

    if user["secret_word"] != account["secret_word"]:
        return {"error": "Incorrect secret word"}

    if len(account["new_password"]) < 6:
        return {"error": "New password must contain at least 6 characters"}

    user["password"] = account["new_password"]

    return {"message": "Password reset successfully"}


# ==========================================
# LOST AND FOUND MANAGEMENT
# ==========================================

# FEATURE 5: Report a Lost Item
@app.post("/report-lost-item")
def report_lost_item(item: dict):

    global next_item_id

    error = validate_fields(
        item,
        ["name", "category", "description", "location", "person_name"]
    )

    if error:
        return {"error": error}

    new_item = {
        "item_id": next_item_id,
        "name": item["name"].strip(),
        "category": item["category"].strip(),
        "description": item["description"].strip(),
        "location": item["location"].strip(),
        "person_name": item["person_name"].strip(),
        "item_type": "Lost",
        "status": "Lost"
    }

    items.append(new_item)
    next_item_id += 1

    return {
        "message": "Lost item reported successfully",
        "item": new_item
    }


# FEATURE 6: Register a Found Item
@app.post("/register-found-item")
def register_found_item(item: dict):

    global next_item_id

    error = validate_fields(
        item,
        ["name", "category", "description", "location", "person_name"]
    )

    if error:
        return {"error": error}

    new_item = {
        "item_id": next_item_id,
        "name": item["name"].strip(),
        "category": item["category"].strip(),
        "description": item["description"].strip(),
        "location": item["location"].strip(),
        "person_name": item["person_name"].strip(),
        "item_type": "Found",
        "status": "Found"
    }

    items.append(new_item)
    next_item_id += 1

    return {
        "message": "Found item registered successfully",
        "item": new_item
    }


# FEATURE 7: View All Items
@app.get("/items")
def view_all_items(item_type: str = "all"):

    if item_type.lower() not in ["all", "lost", "found"]:
        return {"error": "Choose all, lost or found"}

    results = []

    for item in items:
        if item_type.lower() == "all":
            results.append(item)

        elif item["item_type"].lower() == item_type.lower():
            results.append(item)

    return {
        "total_items": len(results),
        "items": results
    }


# FEATURE 8: Find One Item Using Its ID
@app.get("/item")
def get_item(item_id: int):

    if item_id < 1:
        return {"error": "Item ID must be a positive number"}

    item = find_item(item_id)

    if not item:
        return {"error": "Item not found"}

    return {"item": item}


# FEATURE 9: Search Items
@app.get("/search-items")
def search_items(keyword: str):

    if keyword.strip() == "":
        return {"error": "Search keyword cannot be empty"}

    results = []

    for item in items:

        if (
            keyword.lower() in item["name"].lower()
            or keyword.lower() in item["category"].lower()
            or keyword.lower() in item["description"].lower()
            or keyword.lower() in item["location"].lower()
        ):
            results.append(item)

    return {
        "total_results": len(results),
        "results": results
    }


# FEATURE 10: Fully Update an Item
@app.put("/update-item")
def update_item(item_id: int, updated_item: dict):

    if item_id < 1:
        return {"error": "Item ID must be a positive number"}

    error = validate_fields(
        updated_item,
        ["name", "category", "description", "location", "person_name"]
    )

    if error:
        return {"error": error}

    item = find_item(item_id)

    if not item:
        return {"error": "Item not found"}

    item["name"] = updated_item["name"].strip()
    item["category"] = updated_item["category"].strip()
    item["description"] = updated_item["description"].strip()
    item["location"] = updated_item["location"].strip()
    item["person_name"] = updated_item["person_name"].strip()

    return {
        "message": "Item updated successfully",
        "item": item
    }


# FEATURE 11: Partially Update an Item
@app.patch("/update-item")
def partially_update_item(item_id: int, updates: dict):

    if item_id < 1:
        return {"error": "Item ID must be a positive number"}

    item = find_item(item_id)

    if not item:
        return {"error": "Item not found"}

    allowed_fields = [
        "name",
        "category",
        "description",
        "location",
        "person_name"
    ]

    if len(updates) == 0:
        return {"error": "Provide at least one field to update"}

    for field in updates:

        if field not in allowed_fields:
            return {"error": "This field cannot be updated"}

        if not isinstance(updates[field], str):
            return {"error": field + " must be text"}

        if updates[field].strip() == "":
            return {"error": field + " cannot be empty"}

    for field in updates:
        item[field] = updates[field].strip()

    return {
        "message": "Item partially updated successfully",
        "item": item
    }


# FEATURE 12: Delete an Item
@app.delete("/delete-item")
def delete_item(item_id: int):

    if item_id < 1:
        return {"error": "Item ID must be a positive number"}

    item = find_item(item_id)

    if not item:
        return {"error": "Item not found"}

    items.remove(item)

    return {"message": "Item deleted successfully"}


# FEATURE 13: Claim a Found Item
@app.post("/claim-item")
def claim_item(item_id: int, claim: dict):

    if item_id < 1:
        return {"error": "Item ID must be a positive number"}

    error = validate_fields(claim, ["claimer"])

    if error:
        return {"error": error}

    item = find_item(item_id)

    if not item:
        return {"error": "Item not found"}

    if item["item_type"] != "Found":
        return {"error": "Only found items can be claimed"}

    if item["status"] == "Claimed":
        return {"error": "This item has already been claimed"}

    item["status"] = "Claimed"
    item["claimer"] = claim["claimer"].strip()

    return {
        "message": "Item claimed successfully",
        "item": item
    }


# FEATURE 14: View System Statistics
@app.get("/statistics")
def view_statistics():

    total_items = len(items)
    lost_count = 0
    found_count = 0
    claimed_count = 0

    for item in items:

        if item["item_type"] == "Lost":
            lost_count += 1

        elif item["item_type"] == "Found":
            found_count += 1

        if item["status"] == "Claimed":
            claimed_count += 1

    return {
        "total_items": total_items,
        "lost_items": lost_count,
        "found_items": found_count,
        "claimed_items": claimed_count
    }
