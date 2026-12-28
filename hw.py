class BankAccount:
    bank_name = "საქართველოს ბანკი"
    __total_accounts = 0

    def __init__(self, owner, balance=0):
        BankAccount.__total_accounts += 1
        self._owner = owner
        self.__balance = balance
        self.__account_number = f"AN{BankAccount.__total_accounts:04d}"

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("შესატანი თანხა უნდა იყოს დადებითი.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("არასაკმარისი ბალანსი ან არასწორი თანხა.")

    def check_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def change_owner(self, new_owner):
        self._owner = new_owner

    @classmethod
    def get_total_accounts(cls):
        return cls.__total_accounts


# გამოყენების მაგალითი:
acc1 = BankAccount("გიორგი ბერიძე", 500)
acc2 = BankAccount("ნინო კაპანაძე", 1200)

print(acc1.get_account_number())  # AN0001
print(acc2.get_account_number())  # AN0002

acc1.deposit(250)
acc1.withdraw(100)
print(acc1.check_balance())       # 650

acc1.change_owner("ლუკა ბერიძე")
print(acc1._owner)                # ლუკა ბერიძე
print(BankAccount.get_total_accounts())  # 2
