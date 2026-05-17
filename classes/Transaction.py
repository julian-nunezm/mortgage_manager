from datetime import datetime

from functions.constants import *
from functions.formats import *

class Transaction:
    def __init__(self, raw_transaction:dict, source:str, comments:str):
        raw_date = raw_transaction.get('Date')
        raw_amount = raw_transaction.get('Amount')
        # raw_account_number = raw_transaction.get('Account Number')
        raw_transaction_type = raw_transaction.get('Transaction Type')
        raw_transaction_details = raw_transaction.get('Transaction Details')
        # raw_balance = raw_transaction.get('Balance')
        # raw_category = raw_transaction.get('Category')
        # raw_merchant_name = raw_transaction.get('Merchant Name')
        
        self.__source = source
        self.__date = datetime.strptime(raw_date, TRANSACTIONS_DATE_FORMAT).date()
        self.__amount = float(raw_amount)             # positive? = payment towards mortgage
        # self.__account_number = int(raw_account_number)
        self.__transaction_type = raw_transaction_type
        self.__transaction_details = raw_transaction_details
        # self.__balance = float(raw_balance)
        # self.__category = raw_category
        # self.__merchant_name = raw_merchant_name
        self.__comments = comments
    
    def print_tx_details(self):
        print(f"{self.__source} transaction on {self.__date}: ${format_number(self.__amount)} ({self.__transaction_details})")

    def get_dict_version(self):
        transaction_dict = dict(self.__dict__)
        transaction_dict['date'] = transaction_dict.get('date').strftime("%Y-%m-%d")
        return transaction_dict

    def get_date(self) -> datetime:
        return self.__date

    def get_transaction_type(self) -> str:
        return self.__transaction_type
    
    def get_source(self) -> str:
        return self.__source
    
    def get_amount(self) -> float:
        return self.__amount
    
    # Allow the private attribut to be accessed for operations like sorted
    @property
    def date(self):
        return self.__date
