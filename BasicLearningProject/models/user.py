from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, user_id, name, password, role):
        self.user_id = user_id
        self.name = name
        self.password = password
        self.role = role

    @abstractmethod
    def get_max_books_allowed(self):
        # each subclass decides its own limit
        pass

    def check_password(self, password):
        return self.password == password

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "password": self.password,
            "role": self.role,
        }


class Student(User):
    def get_max_books_allowed(self):
        return 3


class Admin(User):
    def get_max_books_allowed(self):
        return 10


def create_user(user_id, name, password, role):
    if role == "admin":
        return Admin(user_id, name, password, role)
    return Student(user_id, name, password, role)
