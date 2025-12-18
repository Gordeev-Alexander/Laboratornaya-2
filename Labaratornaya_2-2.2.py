class BankAccount:
    def __init__(self, account_number="", balance=0.0):
        self.accountNumber = account_number
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    def get_balance(self):
        return self.__balance

def withdraw_with_retry(account):
    while True:
        amount = float(input("Введите сумму для снятия: "))
        if amount <= 0:
            print("Сумма должна быть положительной.")
            continue
        if account.withdraw(amount):
            print(f"Успешно снято {amount:.2f}. Текущий баланс: {account.get_balance():.2f}")
            break
        else:
            print("Недостаточно средств на счёте. Попробуйте снова.")


if __name__ == "__main__":
    account = BankAccount("Fl7704", 2000.0)
    print(f"Ваш счёт: {account.accountNumber}")
    print(f"Текущий баланс: {account.get_balance():.2f}\n")

    try:
        dep = float(input("Хотите пополнить счёт?\nВведите сумму (0 — пропустить):\n"))
        if dep > 0:
            account.deposit(dep)
            print(f"Счёт пополнен. Новый баланс: {account.get_balance():.2f}\n")
    except ValueError:
        print("Пополнение пропущено.\n")

    withdraw_with_retry(account)
