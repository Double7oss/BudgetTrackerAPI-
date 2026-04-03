import enum

class Languages(enum.Enum):
    french = "french"
    arabic = "arabic"
    english = "english"


class Currency(enum.Enum):
    MAD = "MAD"
    EUR = "EUR"
    USD = "USD"


class AccountType(enum.Enum):
    bank = "bank"
    cash = "cash"
    credit_card = "credit_card"


class CategoryType(enum.Enum):
    income = "income"
    expense = "expense"


class Period(enum.Enum):
    weekly = "weekly"
    monthly = "monthly"
    yearly = "yearly"
    custom = "custom"