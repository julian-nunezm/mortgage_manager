from datetime import date
from dateutil.relativedelta import relativedelta
from functions.formats import *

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
            "Mortgage information:",
            f"- Amount: {format_currency(self.__amount, self.__currency)}",
            f"- Initial Date: {format_date(self.__initial_date)}",
            f"- Length: {self.__years_length:,} years ({format_date(end_date)})",
            f"- Current Monthly fee: {format_currency(monthly_fee, self.__currency)}",
            f"- Current Interest rate: {format_percentage(interest_rate)}",
        ]
        print("\n\t".join(data).expandtabs(2))
