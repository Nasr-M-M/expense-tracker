from config import CURRENCY


class Expense:
    def __init__(self, amount, category, description, date, id=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date
        self.id = id

    def format(self):
        return f"{self.category} - {self.description} - {self.amount:.2f} {CURRENCY} - {self.date}"

    @staticmethod
    def from_dict(data):
        return Expense(
            data["amount"],
            data["category"],
            data["description"],
            data["date"],
            data.get("id"),
        )

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
        }

    def __str__(self):
        return self.format()
