import random
import string
import allure

class CourierHelper:
    @staticmethod
    @allure.step("Генерация случайной строки длины {length}")
    def generate_random_string(length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    @classmethod
    @allure.step("Генерация данных нового курьера")
    def generate_courier_data(cls):
        return {
            "login": cls.generate_random_string(10),
            "password": cls.generate_random_string(10),
            "firstName": cls.generate_random_string(10)
        }
