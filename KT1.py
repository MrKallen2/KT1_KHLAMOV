class Client:
    def __init__(self, full_name: str, passport_data: str, client_id: str):
        self.full_name = full_name
        self.passport_data = passport_data
        self.client_id = client_id


class Account:
    def __init__(self, account_number: str, client: Client, initial_balance: float = 0.0):
        self.account_number = account_number
        self.client = client
        # инкапсуляция, скрываем баланс и статус от прямого изменения извне
        self._balance = initial_balance
        self._status = "Активен" 

    # текущий баланс
    def get_balance(self) -> float:
        return self._balance

    # текущий статус
    def get_status(self) -> str:
        return self._status

    
    def block(self):
        self._status = "Заблокирован"
        print(self._status)

    def unblock(self):
        self._status = "Активен"
        print(self._status)

    # пополнение счета
    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("Ошибка: Сумма пополнения должна быть положительной.")
            return False
        if self._status == "Заблокирован":
            print("Ошибка: Нельзя пополнить заблокированный счет.")
            return False
        
        self._balance += amount
        return True

    # снятие денег
    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print("Ошибка: Сумма снятия должна быть положительной.")
            return False
        if self._status == "Заблокирован":
            print("Ошибка: Счет заблокирован. Операция невозможна.")
            return False
        if self._balance < amount:
            print("Ошибка: Недостаточно средств на счете.")
            return False
            
        self._balance -= amount
        return True


class Bank:
    def __init__(self):
        self.clients = []
        self.accounts = []

    # клиенты в базу данных 
    def add_client(self, client: Client):
        self.clients.append(client)

    # создание нового счета для существующего клиента
    def create_account(self, client_id: str, account_number: str, initial_balance: float = 0.0) -> Account:
        found_client = None
        for c in self.clients:
            if c.client_id == client_id:
                found_client = c
                break
        
        if not found_client:
            print(f"Ошибка: Клиент с ID {client_id} не найден в банке.")
            return None
            
        new_account = Account(account_number, found_client, initial_balance)
        self.accounts.append(new_account)
        return new_account

    # поиск счета по его номеру
    def find_account_by_number(self, account_number: str) -> Account:
        for acc in self.accounts:
            if acc.account_number == account_number:
                return acc
        return None

    # переводы между счетами
    def transfer_money(self, from_account_num: str, to_account_num: str, amount: float) -> bool:
        acc_from = self.find_account_by_number(from_account_num)
        acc_to = self.find_account_by_number(to_account_num)

        if not acc_from:
            print(f"Ошибка перевода: Счет отправителя {from_account_num} не найден.")
            return False
        if not acc_to:
            print(f"Ошибка перевода: Счет получателя {to_account_num} не найден.")
            return False

        if acc_from.get_status() == "Заблокирован":
            print(f"Ошибка перевода: Счет отправителя {from_account_num} заблокирован.")
            return False
        if acc_to.get_status() == "Заблокирован":
            print(f"Ошибка перевода: Счет получателя {to_account_num} заблокирован.")
            return False

        if acc_from.get_balance() < amount:
            print(f"Ошибка перевода: На счете {from_account_num} недостаточно средств.")
            return False

        # если все гуд - проводим
        if acc_from.withdraw(amount):
            if acc_to.deposit(amount):
                return True
            else:
                # откат операции, если пополнение сорвалось (на всякий случай)
                acc_from.deposit(amount)
        return False


# Демонстрационный скрипт
if __name__ == "__main__":
    print("=== Инициализация банка и создание клиентов ===")
    sber = Bank()

    client1 = Client("Иванов Иван Иванович", "4508 123456", "id_001")
    client2 = Client("Петрова Анна Сергеевна", "4510 654321", "id_002")

    sber.add_client(client1)
    sber.add_client(client2)

    print("=== Открытие счетов ===")
    acc1 = sber.create_account("id_001", "ACC-100", 5000.0)
    acc2 = sber.create_account("id_002", "ACC-200", 1000.0)

    print(f"Баланс счета ACC-100 ({acc1.client.full_name}): {acc1.get_balance()} руб.")
    print(f"Баланс счета ACC-200 ({acc2.client.full_name}): {acc2.get_balance()} руб.")

    print("\n=== Выполнение стандартных операций ===")
    print("Пополнение ACC-100 на 2000:")
    acc1.deposit(2000)
    print(f"Новый баланс ACC-100: {acc1.get_balance()} руб.")

    print("\nСнятие с ACC-200 суммы 500:")
    acc2.withdraw(500)
    print(f"Новый баланс ACC-200: {acc2.get_balance()} руб.")

    print("\nПеревод 1500 рублей с ACC-100 на ACC-200:")
    if sber.transfer_money("ACC-100", "ACC-200", 1500):
        print("Перевод выполнен успешно!")

    print(f"Баланс ACC-100: {acc1.get_balance()} руб.")
    print(f"Баланс ACC-200: {acc2.get_balance()} руб.")

    print("\n=== Моделирование ошибочных ситуаций ===")
    print("Попытка снять больше, чем есть на ACC-200 (пытаемся снять 5000):")
    acc2.withdraw(5000)

    print("\nПопытка пополнить счет на отрицательную сумму (-300):")
    acc1.deposit(-300)

    print("\n=== Блокировка счета и проверка ограничений ===")
    print("Блокируем счет ACC-100:")
    print("Статус счета до блокировки:", acc1.get_status())
    print("Вызов метода block(): ", end="")
    acc1.block()

    print("\nПопытка снять деньги с заблокированного счета ACC-100:")
    acc1.withdraw(100)

    print("\nПопытка сделать перевод со счета ACC-200 на заблокированный ACC-100:")
    sber.transfer_money("ACC-200", "ACC-100", 200)

    print("\n=== Финальный вывод балансов ===")
    print(f"Итоговый баланс ACC-100: {acc1.get_balance()} руб. (Статус: {acc1.get_status()})")
    print(f"Итоговый баланс ACC-200: {acc2.get_balance()} руб. (Статус: {acc2.get_status()})")
