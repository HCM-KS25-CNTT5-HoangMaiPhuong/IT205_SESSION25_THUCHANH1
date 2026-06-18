class BankAccount:
    bank_name ="Vietcombank"
    transaction_fee = 2000
    def __init__(self,account_number,account_name):
        
        self.__account_number = account_number 
        self.__account_name = account_name
        self.__balance = 0
        
    @property
    def balance (self):
        return self.__balance
    @property
    def account_name (self):
        return self.__account_name
    @account_name.setter
    def account_name (self,new_account_name):
        if not self.validate_account_name(new_account_name):
            raise ValueError ("Tên tài khoản không hợp lệ.")
        self.__account_name = self.normalize_account_name(new_account_name)
        
    @staticmethod
    def normalize_account_name(account_name):
        return " ".join (account_name.split()).upper()
    
    @staticmethod
    def validate_account_number(account_number):
        if isinstance(account_number, str) and len(account_number)== 10:
            return True
        return False        
    @staticmethod
    def validate_account_name(account_name):
        if account_name.strip()=="":
            return False
        return True
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            raise ValueError ("Phí giao dịch không được âm")
        cls.transaction_fee = new_fee
        
        
    def deposit(self,amount):
        self.__balance += amount
    
    def withdraw(self,amount):
        if self.__balance < amount+BankAccount.transaction_fee:
            raise ValueError ("Số dư không đủ.")
        self.__balance -=amount + BankAccount.transaction_fee
        
    def display_info(self):
        print(f"Tên ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_name}")
        print(f"Tên chủ tài khoản: {self.__account_number}")
        print(f"Số dư hiện tại:{self.__balance} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND ")
        
current_account = None
# current_account = BankAccount("1234567890", "HOANG MAI PHUONG")
while True:
    print('''==== VIETCOMBANK DIGIBANK SIMULATIOR ====
    1. Mở tài khoản mới
    2. Xem thông tin tài khoản
    3. Giao dịch nạp/rut tiền
    4. Cập nhật tên chủ tài khoản 
    5. Đổi phí giao dịch hệ thống
    6. Thoát chương trình''')
    choice = input("Chọn chức năng:")
    match choice:
        case "1":
            
            number_account = input("Nhập vào số tài khoản:")
            while True:
                temp = BankAccount.validate_account_number(number_account)
                if(temp== False):
                    print("Số tài khoản không hợp lệ")
                    print("Số tài khoản phải gồm đúng 10 chữ số")
                    number_account = input("Nhập vào số tài khoản có 10 chữ số:")
                
                if (BankAccount.validate_account_number(number_account)== True):
                    name_account = input("Nhập vào tên tài khoản:")
                    name_account=BankAccount.normalize_account_name(name_account)
                    current_account=BankAccount(number_account,name_account)
                    print("Mở tài khoản thành công")
                    print(f"Số tài khoản:{number_account}")
                    print(f"Tên chủ tài khoản:{name_account}")
                    break
        case "2":
            if current_account is None:
                print("Vui lòng mở tài khoản (Chức năng 1) trước")
            else:
                BankAccount.display_info(current_account)
        case "3":
            if current_account is None:
                print("Vui lòng mở tài khoản (Chức năng 1) trước")
            else:
                print("--- GIAO DỊCH NẠP RÚT TIỀN ---")
                print("1. Nạp tiền ")
                print("2. Rút tiền ")
                choice_mini = input("Chọn loại giao dịch (1-2):")
                match choice_mini:
                    case "1":
                        transaction_amount = int(input("Nhập số tiền giao dịch:"))
                        current_account.deposit(transaction_amount)
                        print(f"Nạp tiền thành công : +{transaction_amount} VND")
                        print(f"Số dư mới: {current_account.balance}")
                    case "2":
                        transaction_money= int(input("Nhập số tiền giao dịch:"))
                        current_account.withdraw(transaction_money)
                        print(f"Rút tiên thành công: -{transaction_money} VND")
                        print(f"Phí giao dịch: {BankAccount.transaction_fee} VND")
                        print(f"Số dư mới: {current_account.balance}")
                    case _:
                        print("Lựa chọn không hợp lệ.")
                        break
        case "4" :
            if current_account is None:
                print("Vui lòng mở tài khoản (Chức năng 1) trước")
            else:
                print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_account_name = input("Nhập tên mới:")
                current_account.account_name = new_account_name
                print("Cập nhật thành công")
        case "5":
            if current_account is None:
                print("Vui lòng mở tài khoản (Chức năng 1) trước")
            else:
                print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee}")
                new_transaction_fee = int(input("nhập vào phí giao dịch mới:"))
                try:
                    BankAccount.update_transaction_fee(new_transaction_fee)
                    print(f"Đã cập nhật phí giao dịch trên toanf hệ thống {new_transaction_fee}")
                except ValueError:
                    print("Phí giao dịch không âm")
                    print(f"Phí giao dịch hiện tại vẫn là  {BankAccount.transaction_fee} VND")
        
        case "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
            
