# Python OOP — Classes and Objects (Notes)

These notes cover the concepts taught so far in the FDE-focused Python learning track.

## 1. Classes and objects

A **class** is a blueprint that describes the structure and behaviour of objects.

An **object** is an instance created from a class.

```python
class Customer:
    pass

rahul = Customer()
amit = Customer()
```

- `class` defines a class.
- `Customer` is the class name.
- `pass` is a placeholder for an empty class body.
- `Customer()` creates an object.
- `rahul` and `amit` refer to two separate objects.
- An **instance** is another name for an object created from a class.

Many objects can be created from the same class.

## 2. Instance attributes

An **attribute** is data associated with an object or class.

Instance attributes belong to individual objects. Different objects can have different values.

```python
class Customer:
    pass

rahul = Customer()
amit = Customer()

rahul.name = "Rahul"
rahul.email = "rahul@gmail.com"

amit.name = "Amit"
amit.email = "amit@gmail.com"

print(rahul.name)  # Rahul
print(amit.name)   # Amit
```

Use dot notation (`object.attribute`) to access an attribute.

You can update an attribute by assigning a new value:

```python
rahul.name = "Rahul Sharma"
print(rahul.name)  # Rahul Sharma
```

**Object state** means the current data stored in an object.

## 3. `__init__()` and `self`

`__init__()` is a special method Python calls to initialise a newly created object.

It lets us provide an object's initial information when creating it, instead of assigning every attribute separately afterwards.

```python
class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email

rahul = Customer("Rahul", "rahul@gmail.com")
amit = Customer("Amit", "amit@gmail.com")
```

Understand the important parts:

- `name` and `email` are parameters received during object creation.
- `self` refers to the particular object currently being initialised.
- `self.name = name` stores the received `name` value as an attribute on that object.
- `self.email = email` stores the email on that object.

When Rahul is created, `self` refers to Rahul's object. When Amit is created, `self` refers to Amit's object.

`self` is not a Python keyword, but it is the standard naming convention.

## 4. Instance methods

A **method** is a function defined inside a class.

An **instance method** operates on a particular object. It usually receives `self` so it can access or modify that object's attributes.

```python
class Customer:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def add_money(self, amount):
        self.balance += amount

    def get_balance(self):
        return self.balance

rahul = Customer("Rahul", 1000)
rahul.add_money(500)

print(rahul.get_balance())  # 1500
```

What happens:

1. `__init__()` stores Rahul's name and starting balance.
2. `add_money(500)` adds 500 to Rahul's existing balance.
3. `get_balance()` returns the updated balance.

Important distinction:

- `name` and `balance` are supplied when the object is created.
- `amount` is supplied when the method is called.

### `print()` versus `return`

- `print()` displays information.
- `return` sends a value back to the caller so the rest of the program can use it.

A method that only changes an object's state and does not return a meaningful value can be annotated with `-> None` when we learn type hints.

## 5. Class attributes

A **class attribute** is defined directly inside the class body, outside its methods. It is associated with the class and can be accessed through the class or through its instances.

Use class attributes for information shared by objects.

```python
class Customer:
    company = "TechStore"  # class attribute

    def __init__(self, name):
        self.name = name   # instance attribute

rahul = Customer("Rahul")
amit = Customer("Amit")

print(rahul.name)       # Rahul
print(amit.name)        # Amit

print(rahul.company)    # TechStore
print(amit.company)     # TechStore
print(Customer.company) # TechStore
```

Comparison:

| Instance attribute | Class attribute |
|---|---|
| Belongs to an individual object | Associated with the class |
| Commonly assigned using `self` | Defined directly in the class body |
| Can differ between objects | Shared unless an instance shadows it |
| Example: customer name | Example: company name |

### Changing a class attribute

Assigning through the class changes the class attribute:

```python
Customer.company = "NewTech"

print(rahul.company)  # NewTech
print(amit.company)   # NewTech
```

### Attribute shadowing

Assigning to the attribute through one object creates or updates an instance attribute on that object. This can hide (or **shadow**) the class attribute when accessed through that object.

```python
rahul.company = "PersonalTech"

print(rahul.company)    # PersonalTech
print(amit.company)     # NewTech
print(Customer.company) # NewTech
```

Only Rahul's object has its own `company` attribute now. The class attribute remains `"NewTech"`.

## 6. The overall picture

| Class feature | Purpose |
|---|---|
| Class | Blueprint for creating objects |
| Object / instance | A particular thing created from a class |
| Instance attribute | Data belonging to an individual object |
| `__init__()` | Initialises a newly created object |
| `self` | Refers to the current object |
| Instance method | Performs an operation using or changing an object's data |
| Class attribute | Stores information associated with the class and shared by instances |

A useful mental model:

- **Class:** describes what an object is and can do.
- **`__init__()`:** sets up its initial data.
- **Attributes:** store its data.
- **Methods:** define its behaviour.

## 7. Type hints — brief preview

We briefly introduced basic type hints before deciding to finish the OOP foundation first. We will return to type hints in their proper learning sequence later.

```python
def add_money(balance: int, amount: int) -> int:
    return balance + amount
```

- `balance: int` says an integer is expected.
- `amount: int` says an integer is expected.
- `-> int` says an integer is expected to be returned.

Common basic types:

| Type | Used for | Example |
|---|---|---|
| `str` | Text | `"Rahul"` |
| `int` | Whole numbers | `20` |
| `float` | Decimal numbers | `1500.50` |
| `bool` | True/false values | `True` |
| `None` | No meaningful value | `None` |

**Important:** Python does not automatically enforce ordinary type hints at runtime. Type hints help communicate expectations and support tools such as Pyright and Mypy.

---

## Progress

Completed:
- [x] Classes and objects
- [x] Instance attributes
- [x] `__init__()` and `self`
- [x] Instance methods
- [x] Class attributes

Next:
- [ ] Class methods (`@classmethod`) and `cls`
- [ ] Static methods (`@staticmethod`)
- [ ] Encapsulation
- [ ] Properties (`@property`)
- [ ] Inheritance
- [ ] Method overriding
- [ ] Polymorphism
- [ ] Composition
- [ ] Object relationships

After completing the OOP foundation, continue to the dedicated type-hints section.
