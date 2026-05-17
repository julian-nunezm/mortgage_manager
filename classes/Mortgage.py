from datetime import datetime
from dateutil.relativedelta import relativedelta

class Mortgage:
    # Initialiser
    def __init__(self, amount=float, currency=str, date=datetime, years_length=int, monthly_fee=float, interest_rate=float):
        self.__amount = amount
        self.__currency = currency
        self.__initial_date = date
        self.__years_length = years_length
        self.__monthly_fees = {
            date.date: monthly_fee
        }
        self.__annual_interest_fees = {
            date.date: interest_rate
        }
    
    def get_mortgage_info(self):
        data = [
            "Mortgage information:",
            f"- Amount: {self.__amount:,.2f} {self.__currency}",
            f"- Initial Date: {self.__initial_date:%d %B %Y}",
            f"- Length: {self.__years_length:,} years ({self.__initial_date + relativedelta(years=self.__years_length):%d %B %Y})",
            f"- Current Monthly fee: {list(self.__monthly_fees.values())[0]:,.2f} {self.__currency}",     # TODO: To implement based on the dictionary
            f"- Current Interest rate: {list(self.__annual_interest_fees.values())[0]:.2%}",     # TODO: To implement based on the dictionary
        ]
        print("\n\t".join(data).expandtabs(2))
