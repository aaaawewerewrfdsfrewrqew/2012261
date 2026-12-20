from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass
class Car:
    model: str
    year: int
    manufacturer: str
    engine_volume: float  # об'єм двигуна в літрах
    color: str
    price: float

    def input_data(self) -> None:
        """Введення даних про автомобіль з консолі."""
        self.manufacturer = input("Виробник: ").strip()
        self.model = input("Назва моделі: ").strip()
        self.year = int(input("Рік випуску: ").strip())
        self.engine_volume = float(input("Об'єм двигуна (л): ").strip())
        self.color = input("Колір: ").strip()
        self.price = float(input("Ціна: ").strip())

    def display_info(self) -> None:
        """Виведення інформації про автомобіль."""
        print(
            f"Автомобіль: {self.manufacturer} {self.model} ({self.year}), "
            f"двигун: {self.engine_volume:.1f} л, колір: {self.color}, ціна: {self.price:.2f}"
        )

    def apply_discount(self, percent: float) -> None:
        """Знижує ціну автомобіля на вказаний відсоток."""
        if not 0 <= percent <= 100:
            raise ValueError("Відсоток знижки має бути в межах від 0 до 100.")
        self.price *= 1 - percent / 100

    def age(self, current_year: int | None = None) -> int:
        """Повертає вік автомобіля в роках."""
        year_now = current_year if current_year is not None else date.today().year
        return max(0, year_now - self.year)


@dataclass
class Book:
    title: str
    year: int
    publisher: str
    genre: str
    author: str
    price: float

    def input_data(self) -> None:
        """Введення даних про книгу з консолі."""
        self.title = input("Назва книги: ").strip()
        self.author = input("Автор: ").strip()
        self.publisher = input("Видавництво: ").strip()
        self.genre = input("Жанр: ").strip()
        self.year = int(input("Рік видання: ").strip())
        self.price = float(input("Ціна: ").strip())

    def display_info(self) -> None:
        """Виведення інформації про книгу."""
        print(
            f"Книга: «{self.title}» — {self.author} ({self.year}), "
            f"видавництво: {self.publisher}, жанр: {self.genre}, ціна: {self.price:.2f}"
        )

    def change_price(self, new_price: float) -> None:
        """Оновлює ціну книги."""
        if new_price < 0:
            raise ValueError("Ціна не може бути від'ємною.")
        self.price = new_price

    def is_classic(self, threshold_years: int = 50) -> bool:
        """Перевіряє, чи є книга класикою за віком."""
        return (date.today().year - self.year) >= threshold_years


@dataclass
class Stadium:
    name: str
    opening_date: date
    country: str
    city: str
    capacity: int

    def input_data(self) -> None:
        """Введення даних про стадіон з консолі."""
        self.name = input("Назва стадіону: ").strip()
        date_str = input("Дата відкриття (РРРР-ММ-ДД): ").strip()
        self.opening_date = date.fromisoformat(date_str)
        self.country = input("Країна: ").strip()
        self.city = input("Місто: ").strip()
        self.capacity = int(input("Місткість: ").strip())

    def display_info(self) -> None:
        """Виведення інформації про стадіон."""
        print(
            f"Стадіон: {self.name} ({self.city}, {self.country}), "
            f"відкритий: {self.opening_date.isoformat()}, місткість: {self.capacity:,}"
        )

    def update_capacity(self, new_capacity: int) -> None:
        """Оновлює місткість стадіону після реконструкції."""
        if new_capacity < 0:
            raise ValueError("Місткість не може бути від'ємною.")
        self.capacity = new_capacity

    def years_since_opening(self) -> int:
        """Повертає кількість повних років з моменту відкриття."""
        today = date.today()
        years = today.year - self.opening_date.year
        if (today.month, today.day) < (self.opening_date.month, self.opening_date.day):
            years -= 1
        return max(0, years)


if __name__ == "__main__":
    car = Car("Civic", 2021, "Honda", 1.5, "синій", 21500.0)
    car.apply_discount(10)
    car.display_info()
    print(f"Вік авто: {car.age()} р.\n")

    book = Book("Тіні забутих предків", 1965, "Веселка", "повість", "Михайло Коцюбинський", 320.0)
    book.display_info()
    print(f"Класика: {book.is_classic()}\n")

    stadium = Stadium("Олімпійський", date(1923, 8, 12), "Україна", "Київ", 70050)
    stadium.display_info()
    print(f"Років з відкриття: {stadium.years_since_opening()}")