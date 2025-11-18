## 🧠 Python OOPs — Shorthand Notes (Assignment Summary)

### 🏗️ 1. **Core OOP Concepts**

| Concept                      | Meaning                          | Example                       |
| ---------------------------- | -------------------------------- | ----------------------------- |
| **Class**                    | Blueprint for creating objects   | `class Car:`                  |
| **Object**                   | Instance of a class              | `c1 = Car()`                  |
| **Constructor (`__init__`)** | Auto-runs when object is created | Initialize attributes         |
| **Self**                     | Refers to current object         | `self.name`                   |
| **Method**                   | Function inside a class          | `def display(self):`          |
| **Encapsulation**            | Bundling data + methods          | Private attributes (`_name`)  |
| **Inheritance**              | Child class using parent class   | `class Child(Parent)`         |
| **Polymorphism**             | Same method name, diff behavior  | `area()` for circle/square    |
| **Abstraction**              | Hiding internal details          | Abstract classes / interfaces |

---

### ⚙️ 2. **Class Creation Formula**

```python
class ClassName:
    def __init__(self, attr1, attr2):
        self.attr1 = attr1
        self.attr2 = attr2

    def method(self):
        # some action
```

✅ **Create Object:** `obj = ClassName(value1, value2)`
✅ **Access:** `obj.method()` or `obj.attr1`

---

### 📚 3. **Common Patterns Used in Assignment**

| Problem Type   | Logic Used                   | Python Tip                            |
| -------------- | ---------------------------- | ------------------------------------- |
| Highest/Lowest | `max()` / `min()` + `lambda` | `max(objects, key=lambda x: x.price)` |
| Filtering      | List comprehension           | `[x for x in list if condition]`      |
| Summation      | `sum()` + generator          | `sum(x.price for x in list)`          |
| Display All    | Loop through objects         | `for obj in list: obj.display()`      |

---

### 🧩 4. **Polymorphism Simplified**

* Same method name, different output depending on object.

```python
class Bird:
    def sound(self): print("Chirp")
class Dog:
    def sound(self): print("Bark")
for animal in [Bird(), Dog()]:
    animal.sound()
```

Output → `Chirp`, `Bark`

---

### 💡 5. **Dunder (Magic) Methods**

| Method     | Purpose                  |
| ---------- | ------------------------ |
| `__init__` | Initialize object        |
| `__str__`  | Human-readable output    |
| `__repr__` | Developer representation |
| `__add__`  | Operator overloading (+) |
| `__len__`  | Custom len()             |

Example:

```python
def __str__(self):
    return f"Book: {self.title} by {self.author}"
```

---

### 💼 6. **Mini Summary of 20 Projects**

| #  | Problem              | Core Concept             |
| -- | -------------------- | ------------------------ |
| 1  | Library Book Tracker | Object creation          |
| 2  | Gym Member           | User input → Object list |
| 3  | Laptop Inventory     | Compare values           |
| 4  | Movie Ticket         | Summation of prices      |
| 5  | Student Grades       | Max value logic          |
| 6  | E-Commerce           | Filtering by price       |
| 7  | Car Rental           | Min price selection      |
| 8  | Hotel Room           | Object display           |
| 9  | Teacher Info         | Most experience          |
| 10 | Online Course        | Total fee                |
| 11 | Mobile Shop          | Price filter             |
| 12 | Restaurant Menu      | Category filter          |
| 13 | Employee Payroll     | Salary sum               |
| 14 | Flight Booking       | City filter              |
| 15 | Bus Ticket           | Fare total               |
| 16 | Grocery Store        | Quantity × price         |
| 17 | Real Estate          | Largest area             |
| 18 | Patient Record       | Age filter               |
| 19 | Weather Report       | Max temperature          |
| 20 | Sports Player        | Sport-based filter       |

---

### 🚀 7. **Key Takeaways**

* `Class` = Factory. `Object` = Product.
* Always start with `__init__()` for attributes.
* Use `max/min/sum` with `lambda` for clean logic.
* `display()` method helps print neatly.
* OOPs makes code **reusable, readable, and real-world-friendly.**

💬 *Think of classes like Netflix categories — same structure, different shows (objects)!* 🎬
