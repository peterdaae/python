"""PEP 8 naming conventions, shown on a small example."""

MAX_RETRIES = 3  # constants: UPPER_SNAKE_CASE


class CustomerAccount:  # classes: PascalCase
    def __init__(self, user_id: int, initial_balance: float = 0.0) -> None:
        self.user_id = user_id  # attributes: snake_case
        self.balance = initial_balance
        self._cache: dict[str, object] = {}  # leading underscore: internal use

    def deposit(self, amount: float) -> None:  # methods: snake_case verbs
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount


def calculate_interest(balance: float, rate: float) -> float:  # functions: snake_case
    return balance * rate


orders = [(1, "item1"), (2, "item2")]  # collections: plural names
error_codes = {404: "Not Found", 500: "Server Error"}
