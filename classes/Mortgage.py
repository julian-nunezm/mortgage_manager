import os
from datetime import date
from dateutil.relativedelta import relativedelta

from .Transaction import Transaction
from functions.formats import *
from functions.files import *
from functions.constants import *

# TODO: Document class and methods
class Mortgage:
    # Initialiser
    def __init__(self, amount:float, currency:str, date:date, years_length:int, monthly_fee:float, interest_rate:float):
        self.__amount = amount
        self.__currency = currency
        self.__initial_date = date
        self.__years_length = years_length
        self.__monthly_fees = {
            date: monthly_fee
        }
        self.__annual_interest_rates = {
            date: interest_rate
        }
    
    def get_mortgage_info(self) -> None:
        end_date = self.__initial_date + relativedelta(years=self.__years_length)
        monthly_fee = list(self.__monthly_fees.values())[0]                 # TODO: To implement based on the dictionary
        interest_rate = list(self.__annual_interest_rates.values())[0]      # TODO: To implement based on the dictionary

        data = [
            "\nMortgage information:",
            f"- Amount: {format_currency(self.__amount, self.__currency)}",
            f"- Initial Date: {format_date(self.__initial_date)}",
            f"- Length: {self.__years_length:,} years ({format_date(end_date)})",
            f"- Current Monthly fee: {format_currency(monthly_fee, self.__currency)}",
            f"- Current Interest rate: {format_percentage(interest_rate)}",
        ]
        print("\n\t".join(data).expandtabs(2))

    def read_transactions_from_file(self) -> None:
        "Read transactions from Mortgage and Offset accounts, and add them into the report."
        all_transactions = []
        
        root = os.getcwd()
        dir = os.path.join(root, FILES_DIR)
        all_files = os.listdir(dir)
        # print(files)

        # File types
        file_types = [MORTGAGE, OFFSET]

        for file_type in file_types:
            files = [f for f in all_files if f.startswith(file_type)]
            for file in files:
                filepath = f"{FILES_DIR}/{file}"
                transactions = read_csv_as_dict(filepath)
                transactions = [Transaction(tx, MORTGAGE, PAST_TRANSACTION) for tx in transactions]
                all_transactions += transactions
        self.__past_transactions = sorted(all_transactions, key=lambda tx: tx.date)
        self.get_total_past_transactions()
    
    def get_total_past_transactions(self) -> None:
        print(f"\nTotal past transactions: {format_number(len(self.__past_transactions))}")

