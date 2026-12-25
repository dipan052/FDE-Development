# Python Lists and Dictionaries

## 1. Lists

A **list** stores multiple values in one variable.

```python
contacts = ["Rahul", "Priya", "Amit"]
```

- Lists use square brackets: `[]`.
- A list keeps items in order.
- Each item has a position called an **index**.
- Python indexes start at `0`, not `1`.

```python
print(contacts[0])  # Rahul
print(contacts[2])  # Amit
```

### Adding an item: `append()`

`append()` adds a new item to the end of a list.

```python
contacts.append("Sneha")
```

The list is now:

```python
["Rahul", "Priya", "Amit", "Sneha"]
```

### Removing items

There are two useful ways to remove an item:

**`remove(value)`** removes the first matching value.

```python
contacts.remove("Rahul")
```

**`pop(index)`** removes the item at a particular index.

```python
contacts.pop(1)
```

Remember: after an item is removed, the indexes of the items after it shift.

---

## 2. Dictionaries

A **dictionary** stores information as **key-value pairs**.

Think of a contact card: the label `name` points to a person's name, and `phone` points to their phone number.

```python
rahul = {
    "name": "Rahul",
    "phone": "9876543210",
    "email": "rahul@gmail.com"
}
```

- Dictionaries use curly brackets: `{}`.
- A **key** is the label used to find information.
- A **value** is the information stored under that key.

### Accessing a value

Use its key inside square brackets:

```python
print(rahul["phone"])
```

Output:

```text
9876543210
```

### Adding or updating a value

Use the same assignment syntax for both:

```python
sneha["phone"] = "9876543210"  # Adds phone if it doesn't exist
sneha["city"] = "Howrah"       # Adds city if it doesn't exist
sneha["city"] = "Kolkata"      # Updates the existing city value
```

If the key already exists, its old value is replaced. If it doesn't exist, a new key-value pair is added.

### Removing a dictionary entry

**`del`** removes an entry using its key:

```python
del student["age"]
```

**`pop(key)`** also removes an entry using its key:

```python
student.pop("course")
```

Important difference:

- `list.pop(index)` removes by **index**.
- `dict.pop(key)` removes by **key**.

---

## 3. Combining lists and dictionaries

A contact book needs to store several people, with several details for each person.

A useful structure is:

- The **list** stores all the contacts.
- Each **dictionary** stores one person's details.

```python
contacts = [
    {"name": "Rahul", "phone": "111"},
    {"name": "Priya", "phone": "222"},
    {"name": "Amit", "phone": "333"}
]
```

### Accessing information inside the structure

First, use the list index to choose a contact. Then use the dictionary key to choose a detail.

```python
print(contacts[1]["phone"])
```

Step by step:

1. `contacts[1]` selects the second contact: Priya's dictionary.
2. `["phone"]` selects the phone value from that dictionary.
3. The result is `222`.

### Adding a new contact

Create a dictionary for the new person, then append it to the list:

```python
new_contact = {
    "name": "Sneha",
    "phone": "444"
}

contacts.append(new_contact)
```

Now the `contacts` list contains Rahul, Priya, Amit, and Sneha.

---

## 4. When should you use each?

| Use a list when... | Use a dictionary when... |
|---|---|
| You have a collection of items. | You have related details described by labels. |
| You want to access items by position. | You want to access values by key. |
| Example: a list of contact names. | Example: one contact's name and phone number. |

For a contact book, combine them: use a **list of dictionaries**.

---

## 5. Quick reference

| Task | Syntax |
|---|---|
| Create a list | `items = ["A", "B"]` |
| Access a list item | `items[0]` |
| Add to a list | `items.append("C")` |
| Remove a list value | `items.remove("A")` |
| Remove a list item by index | `items.pop(0)` |
| Create a dictionary | `person = {"name": "Rahul"}` |
| Access a dictionary value | `person["name"]` |
| Add/update a dictionary value | `person["city"] = "Kolkata"` |
| Delete a dictionary entry | `del person["name"]` |
| Remove a dictionary entry | `person.pop("name")` |
| Access a nested value | `contacts[0]["phone"]` |
| Add a contact dictionary | `contacts.append(new_contact)` |

## Key idea to remember

A **list** helps you manage multiple items. A **dictionary** helps you describe one item using named details. A contact book combines both: a list containing one dictionary per contact.
