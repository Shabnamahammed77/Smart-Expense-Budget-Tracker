class Expense:
    def __init__(self, date, category, amount, note):
        self.date = date
        self.category = category
        self.amount = amount
        self.note = note

    def to_string(self):
        return f"{self.date},{self.category},{self.amount},{self.note}\n"
