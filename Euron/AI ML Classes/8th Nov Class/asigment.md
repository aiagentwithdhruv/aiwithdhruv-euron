A. Inheritance 
Create a class Vehicle with attributes brand and model. Inherit it into Car and Bike classes and display their details.
Implement multilevel inheritance with classes Person → Employee → Manager and show how attributes are passed down.
Create a base class Shape and derived classes Circle, Rectangle, and Triangle with a method area(). Demonstrate polymorphism by calling the same method on different objects.
Demonstrate multiple inheritance using classes Teacher and Researcher inherited into a Professor class.
Write a program to show how to override a parent method in a child class and still call the parent version using super().
Implement a class hierarchy for an E-commerce system (User → Customer → PrimeCustomer) where each class adds new features.

B. Polymorphism
Create two classes Dog and Cat both having a method speak(). Write a function that takes an animal object and calls its speak() method.
Demonstrate operator overloading by defining __add__ for a class Point to add two coordinate points.
Build a class BankAccount and overload the > operator to compare two accounts based on balance.
Implement a method overriding example where both parent and child classes have a function calculate_salary().
Create a class Vector and overload __mul__ to perform dot product multiplication.

C. Decorators 
Write a decorator @time_it to measure execution time of a function.
Create a decorator @require_login to check user authentication before executing a function.
Write a decorator that logs the name and arguments of any function being executed.
Build a decorator @cache_result that stores and reuses previously computed results of a function.
Create a class-based decorator to count how many times a function is called.

D. Dunder (Magic) Methods 
Implement __str__ and __repr__ in a class Book to display custom string output.
Create a class Temperature and overload __lt__ and __eq__ to compare temperatures.
Implement __len__, __getitem__, and __setitem__ for a custom list-like class CustomList.
Define a class Fraction that supports +, -, and * using __add__, __sub__, and __mul__.
Implement a class Logger where object deletion triggers __del__ to print “Logger closed.”

E. File Handling 
Write a program to read a CSV file and print rows where a column value matches user input.
Create a program to merge two text files into one and remove duplicate lines.
Implement a script that counts the number of words, lines, and characters in a file.
Write a program to store and retrieve JSON data representing employee records.
Develop a program that logs errors into a file every time an exception occurs during execution.

F. Access Modifiers (Public, Private, Protected) 
Create a class Student with public, protected, and private attributes. Demonstrate access from inside and outside the class.
Build a class Account with a private balance variable and methods to deposit and withdraw money safely.
Demonstrate how protected attributes can be accessed in derived classes but not directly from objects.
Write a class Product where the price is a private variable, and define getter/setter methods to validate updates (use property decorators).