
# Object-Oriented Programming (OOP) Theory

Object-Oriented Programming (OOP) là mô hình lập trình tổ chức code thành **objects (đối tượng)**.
Mỗi object chứa:

- **Attributes (data / thuộc tính)**
- **Methods (functions / phương thức)**

OOP giúp:

- tái sử dụng code
- dễ bảo trì
- dễ mở rộng hệ thống
- mô hình hóa các hệ thống phức tạp

---

# 4 Core Principles of OOP

## 1. Encapsulation (Đóng gói)

Encapsulation là việc **gói dữ liệu và phương thức vào trong một class** và **hạn chế truy cập trực tiếp vào dữ liệu**.

Dữ liệu thường được phân loại:

- public
- protected
- private

### Ví dụ

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance
```

Ở đây `__balance` là **private variable**.

Người dùng không thể truy cập trực tiếp mà phải thông qua method.

### Mục đích

- bảo vệ dữ liệu
- kiểm soát quyền truy cập
- giảm lỗi trong hệ thống

---

## 2. Inheritance (Kế thừa)

Inheritance cho phép **class con kế thừa thuộc tính và phương thức từ class cha**.

Điều này giúp:

- tái sử dụng code
- mở rộng chức năng

### Ví dụ

```python
class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def bark(self):
        print("Woof")
```

`Dog` kế thừa từ `Animal`.

### Types of Inheritance

- Single inheritance
- Multiple inheritance
- Multilevel inheritance
- Hierarchical inheritance

---

## 3. Polymorphism (Đa hình)

Polymorphism nghĩa là **một interface nhưng nhiều cách thực thi khác nhau**.

### Ví dụ

```python
class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def speak(self):
        print("Woof")

class Cat(Animal):
    def speak(self):
        print("Meow")
```

Cùng method `speak()` nhưng behavior khác nhau.

### Types

**Method Overloading**  
Cùng tên method nhưng khác tham số.

**Method Overriding**  
Class con override method của class cha.

---

## 4. Abstraction (Trừu tượng)

Abstraction là việc **ẩn chi tiết implementation và chỉ cung cấp interface cần thiết**.

Người dùng chỉ cần biết **what the object does**,
không cần biết **how it works**.

### Ví dụ

```python
from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):

    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r * self.r
```

`Shape` là abstract class.

Class con phải implement method `area()`.

---

# OOP Terminology

| Term | Meaning |
|-----|-----|
Class | blueprint để tạo object |
Object | instance của class |
Attribute | dữ liệu của object |
Method | function của object |
Constructor | hàm khởi tạo object |
Inheritance | class kế thừa class khác |
Encapsulation | đóng gói dữ liệu |
Polymorphism | nhiều hình thức |
Abstraction | ẩn chi tiết implementation |

---

# Example Combining OOP Principles

```python
class Animal:

    def speak(self):
        pass


class Dog(Animal):

    def speak(self):
        print("Woof")


class Cat(Animal):

    def speak(self):
        print("Meow")
```

Trong ví dụ này:

- **Inheritance**: Dog và Cat kế thừa Animal
- **Polymorphism**: method `speak()` có behavior khác nhau
- **Abstraction**: Animal cung cấp interface
- **Encapsulation**: dữ liệu được quản lý trong class

---

# Advantages of OOP

- modular code
- reusable components
- easier debugging
- easier maintenance
- scalable system design

---

# Summary

4 tính chất quan trọng của OOP:

1. **Encapsulation** – đóng gói dữ liệu  
2. **Inheritance** – kế thừa class  
3. **Polymorphism** – một interface nhiều behavior  
4. **Abstraction** – ẩn chi tiết implementation  

Đây là nền tảng của hầu hết các ngôn ngữ lập trình hiện đại như:

- Python
- Java
- C++
- C#
- Kotlin
