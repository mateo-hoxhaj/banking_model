import tkinter as tk
from tkinter import ttk, messagebox
import re

# =========================
# Backend: Bank System
# =========================

class Client:
    def __init__(self, id, first_name, last_name, birth_year, phone):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.birth_year = birth_year
        self.phone = phone
        self.accounts = {}

class Account:
    def __init__(self, id, currency, balance, client_id):
        self.id = id
        self.currency = currency
        self.balance = balance
        self.client_id = client_id

class BankSystem:
    def __init__(self):
        self.clients = {}
        self.accounts = {}
        self.interest = {'ALL': 7.5, 'USD': 5.6, 'EUR': 4.3, 'GBP': 3.8}
        self.allowed_currencies = set(self.interest.keys())

    # Helper for showing output in the GUI
    def get_output(self, func, *args):
        import io, sys
        old_stdout = sys.stdout
        sys.stdout = mystdout = io.StringIO()
        func(*args)
        sys.stdout = old_stdout
        return mystdout.getvalue()

    def add_client(self, id, first_name, last_name, birth_year, phone):
        if id in self.clients:
            print("Klienti nuk mund të regjistrohet. ID nuk eshte unike.")
            return
        if not (len(id) == 7 and id.startswith('K0') and id.endswith('A')):
            print("Klienti nuk mund të regjistrohet. ID nuk eshte e rregullt.")
            return
        try:
            birth_year = int(birth_year)
        except:
            print("Klienti nuk mund të regjistrohet. Viti i lindjes nuk eshte i rregullt.")
            return
        if not (1930 <= birth_year <= 1995):
            print("Klienti nuk mund të regjistrohet. Viti i lindjes nuk eshte i rregullt.")
            return
        if not re.match(r'^(067|068|069)\d{7}$', phone):
            print("Klienti nuk mund të regjistrohet. Numri i telefonit nuk eshte i rregullt.")
            return
        self.clients[id] = Client(id, first_name, last_name, birth_year, phone)
        print(f"Klienti {first_name} {last_name} u regjistrua me sukses.")

    def add_account(self, acc_id, client_id, currency, balance):
        if acc_id in self.accounts:
            print("Llogaria nuk mund të regjistrohet. ID nuk eshte unike.")
            return
        if not (len(acc_id) == 8 and acc_id.startswith('L0') and acc_id.endswith('Z')):
            print("Llogaria nuk mund të regjistrohet. ID nuk eshte e rregullt.")
            return
        if client_id not in self.clients:
            print("Llogaria nuk mund të regjistrohet. ID e klientit nuk ekziston.")
            return
        if currency not in self.allowed_currencies:
            print("Llogaria nuk mund të regjistrohet. Monedha nuk eshte e rregullt.")
            return
        try:
            balance = int(balance)
        except:
            print("Llogaria nuk mund të regjistrohet. Gjendja nuk mund te jete negative.")
            return
        if balance < 0:
            print("Llogaria nuk mund të regjistrohet. Gjendja nuk mund te jete negative.")
            return
        client = self.clients[client_id]
        if currency in client.accounts:
            print("Llogaria nuk mund të regjistrohet. Klienti nuk mund te kete me shume se nje llogari me te njejten monedhe.")
            return
        account = Account(acc_id, currency, balance, client_id)
        self.accounts[acc_id] = account
        client.accounts[currency] = account
        print(f"Llogaria ne {currency} me gjendje {balance} e klientit {client.first_name} {client.last_name} u regjistrua me sukses.")

    def withdraw(self, acc_id, amount):
        if acc_id not in self.accounts:
            print("Terheqja nuk mund te kryhet. ID e llogarise nuk ekziston.")
            return
        try:
            amount = int(amount)
        except:
            print("Terheqja nuk mund te kryhet. Sasia nuk mund te jete negative.")
            return
        if amount < 0:
            print("Terheqja nuk mund te kryhet. Sasia nuk mund te jete negative.")
            return
        account = self.accounts[acc_id]
        if amount > account.balance:
            print("Terheqja nuk mund te kryhet. Gjendja nuk eshte e mjaftueshme.")
            return
        account.balance -= amount
        client = self.clients[account.client_id]
        print(f"Klienti {client.first_name} {client.last_name} terhoqi {amount} {account.currency} me sukses. Gjendja e mbetur: {account.balance} {account.currency}.")

    def deposit(self, acc_id, amount):
        if acc_id not in self.accounts:
            print("Depozitimi nuk mund te kryhet. ID e llogarise nuk ekziston.")
            return
        try:
            amount = int(amount)
        except:
            print("Depozitimi nuk mund te kryhet. Sasia nuk mund te jete negative.")
            return
        if amount < 0:
            print("Depozitimi nuk mund te kryhet. Sasia nuk mund te jete negative.")
            return
        account = self.accounts[acc_id]
        account.balance += amount
        client = self.clients[account.client_id]
        print(f"Klienti {client.first_name} {client.last_name} depozitoi {amount} {account.currency} me sukses. Gjendja e re: {account.balance} {account.currency}.")

    def transfer(self, from_acc, to_acc, amount):
        if from_acc not in self.accounts:
            print("Transferta nuk mund te kryhet. ID e llogarise transferuese nuk ekziston.")
            return
        if to_acc not in self.accounts:
            print("Transferta nuk mund te kryhet. ID e llogarise pritese nuk ekziston.")
            return
        from_account = self.accounts[from_acc]
        to_account = self.accounts[to_acc]
        if from_account.currency != to_account.currency:
            print("Transferta nuk mund te kryhet. Llogarite nuk jane ne te njejten monedhe.")
            return
        try:
            amount = int(amount)
        except:
            print("Transferta nuk mund te kryhet. Gjendja e llogarise transferuese nuk mjafton.")
            return
        if amount > from_account.balance:
            print("Transferta nuk mund te kryhet. Gjendja e llogarise transferuese nuk mjafton.")
            return
        from_account.balance -= amount
        to_account.balance += amount
        from_client = self.clients[from_account.client_id]
        to_client = self.clients[to_account.client_id]
        print(f"Klienti {from_client.first_name} {from_client.last_name} i transferoi klientit {to_client.first_name} {to_client.last_name} {amount} {from_account.currency} me sukses.")

    def apply_interest(self, acc_id):
        if acc_id not in self.accounts:
            print("Interesi nuk mund te perfitohet. ID e llogarise nuk ekziston.")
            return
        account = self.accounts[acc_id]
        rate = self.interest[account.currency]
        interest_amount = int(account.balance * rate / 100)
        account.balance += interest_amount
        client = self.clients[account.client_id]
        print(f"Klienti {client.first_name} {client.last_name} perftoi interes ne llogarine ne {account.currency}. Gjendja e re: {account.balance}")

    def change_interest(self, currency, new_rate):
        if currency not in self.allowed_currencies:
            print("Interesi nuk mund te ndryshohet. Monedha nuk eshte e rregullt.")
            return
        try:
            new_rate = float(new_rate)
        except:
            print("Interesi nuk mund te ndryshohet. Vlera e re nuk eshte e pranueshme.")
            return
        if not (0 < new_rate < 20):
            print("Interesi nuk mund te ndryshohet. Vlera e re nuk eshte e pranueshme.")
            return
        self.interest[currency] = new_rate
        print(f"Interesi i monedhes {currency} u be {new_rate}%.")

    def list_clients(self):
        print("=====================")
        print("Lista e klienteve")
        print("=====================")
        for client in self.clients.values():
            print("[Klienti]")
            print(client.id)
            print(f"{client.first_name} {client.last_name}")
            print(client.birth_year)
            print(client.phone)
            for acc in client.accounts.values():
                print("[Llogaria]")
                print(acc.id)
                print(acc.currency)
                print(acc.balance)

    def list_accounts(self, currency):
        if currency not in self.allowed_currencies:
            print("Llogarite nuk mund te listohen. Monedha nuk eshte e rregullt.")
            return
        print("==============================")
        print(f"Lista e llogarive ne {currency}")
        print("==============================")
        for acc in self.accounts.values():
            if acc.currency == currency:
                client = self.clients[acc.client_id]
                print("[Llogaria]")
                print(acc.id)
                print(f"{client.first_name} {client.last_name}")
                print(acc.balance)

    def delete_account(self, acc_id):
        if acc_id not in self.accounts:
            print("Llogaria nuk mund te fshihet. ID nuk ekziston.")
            return
        acc = self.accounts[acc_id]
        if acc.balance != 0:
            print("Llogaria nuk mund te fshihet. Gjendja nuk eshte zero.")
            return
        client = self.clients[acc.client_id]
        del client.accounts[acc.currency]
        del self.accounts[acc_id]
        print(f"Llogaria ne {acc.currency} e klientit {client.first_name} {client.last_name} u fshi me sukses.")

    def delete_client(self, client_id):
        if client_id not in self.clients:
            print("Klienti nuk mund te fshihet. ID nuk ekziston.")
            return
        client = self.clients[client_id]
        if client.accounts:
            print("Klienti nuk mund te fshihet. Ai ka llogari te hapura.")
            return
        print(f"Klienti {client.first_name} {client.last_name} u fshi me sukses.")
        del self.clients[client_id]

# =========================
# Frontend: Tkinter GUI
# =========================

class BankApp:
    def __init__(self, root):
        self.bank = BankSystem()
        self.root = root
        self.root.title("Simple Bank System")
        self.setup_ui()

    def setup_ui(self):
        tab_control = ttk.Notebook(self.root)

        # Tab 1: Add Client
        tab1 = ttk.Frame(tab_control)
        tab_control.add(tab1, text='Add Client')
        self.setup_add_client(tab1)

        # Tab 2: Add Account
        tab2 = ttk.Frame(tab_control)
        tab_control.add(tab2, text='Add Account')
        self.setup_add_account(tab2)

        # Tab 3: Deposit/Withdraw
        tab3 = ttk.Frame(tab_control)
        tab_control.add(tab3, text='Deposit/Withdraw')
        self.setup_deposit_withdraw(tab3)

        # Tab 4: Transfer
        tab4 = ttk.Frame(tab_control)
        tab_control.add(tab4, text='Transfer')
        self.setup_transfer(tab4)

        # Tab 5: Interest
        tab5 = ttk.Frame(tab_control)
        tab_control.add(tab5, text='Interest')
        self.setup_interest(tab5)

        # Tab 6: List Clients/Accounts
        tab6 = ttk.Frame(tab_control)
        tab_control.add(tab6, text='List/Remove')
        self.setup_list_remove(tab6)

        tab_control.pack(expand=1, fill='both')

    def setup_add_client(self, frame):
        tk.Label(frame, text="ID:").grid(row=0, column=0)
        tk.Label(frame, text="First Name:").grid(row=1, column=0)
        tk.Label(frame, text="Last Name:").grid(row=2, column=0)
        tk.Label(frame, text="Birth Year:").grid(row=3, column=0)
        tk.Label(frame, text="Phone:").grid(row=4, column=0)

        self.client_id = tk.Entry(frame)
        self.client_fname = tk.Entry(frame)
        self.client_lname = tk.Entry(frame)
        self.client_birth = tk.Entry(frame)
        self.client_phone = tk.Entry(frame)

        self.client_id.grid(row=0, column=1)
        self.client_fname.grid(row=1, column=1)
        self.client_lname.grid(row=2, column=1)
        self.client_birth.grid(row=3, column=1)
        self.client_phone.grid(row=4, column=1)

        tk.Button(frame, text="Add Client", command=self.add_client).grid(row=5, columnspan=2)

    def add_client(self):
        args = [
            self.client_id.get(),
            self.client_fname.get(),
            self.client_lname.get(),
            self.client_birth.get(),
            self.client_phone.get()
        ]
        result = self.bank.get_output(self.bank.add_client, *args)
        messagebox.showinfo("Result", result)

    def setup_add_account(self, frame):
        tk.Label(frame, text="Account ID:").grid(row=0, column=0)
        tk.Label(frame, text="Client ID:").grid(row=1, column=0)
        tk.Label(frame, text="Currency (ALL/USD/EUR/GBP):").grid(row=2, column=0)
        tk.Label(frame, text="Balance:").grid(row=3, column=0)

        self.acc_id = tk.Entry(frame)
        self.acc_client_id = tk.Entry(frame)
        self.acc_currency = tk.Entry(frame)
        self.acc_balance = tk.Entry(frame)

        self.acc_id.grid(row=0, column=1)
        self.acc_client_id.grid(row=1, column=1)
        self.acc_currency.grid(row=2, column=1)
        self.acc_balance.grid(row=3, column=1)

        tk.Button(frame, text="Add Account", command=self.add_account).grid(row=4, columnspan=2)

    def add_account(self):
        args = [
            self.acc_id.get(),
            self.acc_client_id.get(),
            self.acc_currency.get(),
            self.acc_balance.get()
        ]
        result = self.bank.get_output(self.bank.add_account, *args)
        messagebox.showinfo("Result", result)

    def setup_deposit_withdraw(self, frame):
        tk.Label(frame, text="Account ID:").grid(row=0, column=0)
        tk.Label(frame, text="Amount:").grid(row=1, column=0)

        self.trans_acc_id = tk.Entry(frame)
        self.trans_amount = tk.Entry(frame)

        self.trans_acc_id.grid(row=0, column=1)
        self.trans_amount.grid(row=1, column=1)

        tk.Button(frame, text="Deposit", command=self.deposit).grid(row=2, column=0)
        tk.Button(frame, text="Withdraw", command=self.withdraw).grid(row=2, column=1)

    def deposit(self):
        acc_id = self.trans_acc_id.get()
        amount = self.trans_amount.get()
        result = self.bank.get_output(self.bank.deposit, acc_id, amount)
        messagebox.showinfo("Result", result)

    def withdraw(self):
        acc_id = self.trans_acc_id.get()
        amount = self.trans_amount.get()
        result = self.bank.get_output(self.bank.withdraw, acc_id, amount)
        messagebox.showinfo("Result", result)

    def setup_transfer(self, frame):
        tk.Label(frame, text="From Account ID:").grid(row=0, column=0)
        tk.Label(frame, text="To Account ID:").grid(row=1, column=0)
        tk.Label(frame, text="Amount:").grid(row=2, column=0)

        self.transfer_from = tk.Entry(frame)
        self.transfer_to = tk.Entry(frame)
        self.transfer_amount = tk.Entry(frame)

        self.transfer_from.grid(row=0, column=1)
        self.transfer_to.grid(row=1, column=1)
        self.transfer_amount.grid(row=2, column=1)

        tk.Button(frame, text="Transfer", command=self.transfer).grid(row=3, columnspan=2)

    def transfer(self):
        from_acc = self.transfer_from.get()
        to_acc = self.transfer_to.get()
        amount = self.transfer_amount.get()
        result = self.bank.get_output(self.bank.transfer, from_acc, to_acc, amount)
        messagebox.showinfo("Result", result)

    def setup_interest(self, frame):
        tk.Label(frame, text="Account ID:").grid(row=0, column=0)
        self.interest_acc_id = tk.Entry(frame)
        self.interest_acc_id.grid(row=0, column=1)
        tk.Button(frame, text="Apply Interest", command=self.apply_interest).grid(row=1, columnspan=2)

        tk.Label(frame, text="Currency:").grid(row=2, column=0)
        tk.Label(frame, text="New Rate:").grid(row=3, column=0)
        self.interest_currency = tk.Entry(frame)
        self.interest_new_rate = tk.Entry(frame)
        self.interest_currency.grid(row=2, column=1)
        self.interest_new_rate.grid(row=3, column=1)
        tk.Button(frame, text="Change Interest", command=self.change_interest).grid(row=4, columnspan=2)

    def apply_interest(self):
        acc_id = self.interest_acc_id.get()
        result = self.bank.get_output(self.bank.apply_interest, acc_id)
        messagebox.showinfo("Result", result)

    def change_interest(self):
        currency = self.interest_currency.get()
        new_rate = self.interest_new_rate.get()
        result = self.bank.get_output(self.bank.change_interest, currency, new_rate)
        messagebox.showinfo("Result", result)

    def setup_list_remove(self, frame):
        # List clients
        tk.Button(frame, text="Show Clients", command=self.show_clients).grid(row=0, column=0)
        # List accounts by currency
        tk.Label(frame, text="Currency:").grid(row=1, column=0)
        self.list_currency = tk.Entry(frame)
        self.list_currency.grid(row=1, column=1)
        tk.Button(frame, text="Show Accounts", command=self.show_accounts).grid(row=1, column=2)
        # Remove account
        tk.Label(frame, text="Account ID:").grid(row=2, column=0)
        self.del_acc_id = tk.Entry(frame)
        self.del_acc_id.grid(row=2, column=1)
        tk.Button(frame, text="Delete Account", command=self.delete_account).grid(row=2, column=2)
        # Remove client
        tk.Label(frame, text="Client ID:").grid(row=3, column=0)
        self.del_client_id = tk.Entry(frame)
        self.del_client_id.grid(row=3, column=1)
        tk.Button(frame, text="Delete Client", command=self.delete_client).grid(row=3, column=2)
        # Text box for output
        self.clients_text = tk.Text(frame, height=20, width=80)
        self.clients_text.grid(row=4, column=0, columnspan=3)

    def show_clients(self):
        result = self.bank.get_output(self.bank.list_clients)
        self.clients_text.delete(1.0, tk.END)
        self.clients_text.insert(tk.END, result)

    def show_accounts(self):
        currency = self.list_currency.get()
        result = self.bank.get_output(self.bank.list_accounts, currency)
        self.clients_text.delete(1.0, tk.END)
        self.clients_text.insert(tk.END, result)

    def delete_account(self):
        acc_id = self.del_acc_id.get()
        result = self.bank.get_output(self.bank.delete_account, acc_id)
        messagebox.showinfo("Result", result)

    def delete_client(self):
        client_id = self.del_client_id.get()
        result = self.bank.get_output(self.bank.delete_client, client_id)
        messagebox.showinfo("Result", result)

# =========================
# Main
# =========================

if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()
