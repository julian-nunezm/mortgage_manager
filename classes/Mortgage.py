import os
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta

from .Transaction import Transaction
from functions.formats import *
from functions.files import *
from functions.constants import *
from functions.dates import *
from functions.transactions import *

# TODO: Document class and methods
class Mortgage:
    # Initialiser
    def __init__(self, amount:float, currency:str, initial_date:date, years_length:int, monthly_fee:float, interest_rate:float):
        self.__amount = amount
        self.__currency = currency
        self.__initial_date = initial_date
        self.__years_length = years_length
        self.__end_date = self.__initial_date + relativedelta(years=self.__years_length)
        self.__monthly_fees = {
            initial_date: monthly_fee
        }
        self.__annual_interest_rates = {
            initial_date: interest_rate,
            date(2025, 2, 28): 0.0604,
            date(2025, 5, 30): 0.0579,
            date(2025, 8, 25): 0.0554,
            date(2026, 2, 13): 0.0579,
            date(2026, 3, 27): 0.0604,
            date(2026, 5, 15): 0.0629,
        }
    
    def get_mortgage_info(self) -> None:
        monthly_fee = list(self.__monthly_fees.values())[0]                 # TODO: To implement based on the dictionary
        interest_rate = list(self.__annual_interest_rates.values())[0]      # TODO: To implement based on the dictionary

        data = [
            "\nMortgage information:",
            f"- Amount: {format_currency(self.__amount, self.__currency)}",
            f"- Initial Date: {format_date(self.__initial_date)}",
            f"- Length: {self.__years_length:,} years ({format_date(self.__end_date)})",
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
                transactions = [Transaction(tx, file_type, PAST_TRANSACTION) for tx in transactions]
                all_transactions += transactions
        self.__past_transactions = sorted(all_transactions, key=lambda tx: tx.date)
        self.get_total_past_transactions()
    
    def get_total_past_transactions(self) -> None:
        print(f"\nTotal past transactions: {format_number(len(self.__past_transactions))}")

    def process_mortgage(self) -> None:
        if not self.__past_transactions:
            raise RuntimeError("There are no past transactions loaded.")
        print("\nProcessing the mortgage transactions...")
        
        first_tx_date = self.__past_transactions[0].get_date()
        last_tx_date = self.__past_transactions[-1].get_date()

        print(f"\t- Date range from {format_date(first_tx_date)} to {format_date(last_tx_date)}".expandtabs(2))

        balance_for_interest = 0
        tx_date = first_tx_date
        total_interest = 0
        interest_dates = []
        mortgage_balance = 0
        offset_balance = 0
        monthly_interest = 0
        monthly_saved_interest = 0
        total_saved_interest = 0
        daily_totals = []

        # Filter functions
        def tx_per_day(tx) -> bool:
            "Transactions on each day (Exclude INTEREST CHARGED and FEES to include the calculated ones.)"
            return (
                tx.get_date() == tx_date
                and tx.get_transaction_type() not in ('INTEREST CHARGED', 'FEES')
                # and tx.get_amount() != 0
            )

        while (
            balance_for_interest >= 0
            # and tx_date <= date(2026,5,5)          # Testing
            # and tx_date <= self.__end_date
            and tx_date <= last_tx_date
        ):
            # Get the next repayment date (month's last weekday) and add it to the list if doesn't already exist.
            interest_date = get_month_last_weekday(tx_date.year, tx_date.month)
            if interest_date not in interest_dates:
                interest_dates.append(interest_date)
            
            # Get transactions for the day
            day_transactions = list(filter(tx_per_day, self.__past_transactions))

            # Print day details if there are transactions 
            print("-"*50)
            print(f"Date: {tx_date}")
            print(f"Transactions: {format_number(len(day_transactions))}")
                
            # Get mortgages and offset subtotals for the day
            day_mortgage_subtotal, day_offset_subtotal = get_day_subtotals(day_transactions)
            
            # Calculation of the mortgage balance at each day
            mortgage_balance += day_mortgage_subtotal
            offset_balance += day_offset_subtotal
            print_day_details_in_process(f"Mortgage: {format_currency(mortgage_balance)} | Offset: {format_currency(offset_balance)}")

            if tx_date >= self.__initial_date:
                if tx_date in interest_dates:
                    # Monthly Fee
                    if len(interest_dates) > 1: # date(2025, 2, 28): 0.0604,2024-03-27
                        transaction_type = 'FEES'
                        transaction_details = 'LOAN SERVICE FEE'
                        new_mortgage_transaction = {
                            'Date': tx_date.strftime(TRANSACTIONS_DATE_FORMAT),
                            'Amount': str(MONTHLY_FEE * -1),
                            'Transaction Type': transaction_type,
                            'Transaction Details': transaction_details,
                        }
                        new_mortgage_transaction = Transaction(new_mortgage_transaction, MORTGAGE, comments=CALCULATED_TRANSACTION)
                        self.__past_transactions.append(new_mortgage_transaction)
                        mortgage_balance += (MONTHLY_FEE * -1)
                        print_day_details_in_process(f'-> Fee charged on {tx_date}: {format_currency(MONTHLY_FEE)}', True)
                    
                    print_day_details_in_process(f"New Mortgage value: {format_currency(mortgage_balance)}", True)
                
                # Calculate interest only if the mortgage is still active
                if mortgage_balance < 0:                                        # The interest calculation starts when the mortgage started

                    # Validate if it's the date to pay the repayment
                    if tx_date in interest_dates:
                        # Monthly Interest
                        transaction_type = transaction_details = 'INTEREST CHARGED'
                        new_mortgage_transaction = {
                            'Date': tx_date.strftime(TRANSACTIONS_DATE_FORMAT),
                            'Amount': str(monthly_interest * -1),
                            'Transaction Type': transaction_type,
                            'Transaction Details': transaction_details,
                        }
                        new_mortgage_transaction = Transaction(new_mortgage_transaction, MORTGAGE, comments=CALCULATED_TRANSACTION)
                        self.__past_transactions.append(new_mortgage_transaction)
                        mortgage_balance += (monthly_interest * -1)
                        print_day_details_in_process(f'-> Interest at {tx_date}: {format_currency(monthly_interest)}', True)
                        
                        print_day_details_in_process(f"New Mortgage value: {format_currency(mortgage_balance)}", True)
                        print_day_details_in_process('---', True)
                        
                        monthly_interest = 0
                        monthly_saved_interest = 0

                    balance_for_interest = (mortgage_balance * -1) - offset_balance
                    print_day_details_in_process(f"Interest to be calculated over: {format_currency(balance_for_interest)}")

                    # Validate if the interest rate changes on this day
                    if tx_date in self.__annual_interest_rates.keys():
                        interest_rate = self.__annual_interest_rates.get(tx_date)
                        print_day_details_in_process(f"[New interest rate: {interest_rate * 100}%]")

                    # Calculartion of daily interest
                    day_interest = interest_rate / 365
                    daily_interest = balance_for_interest * day_interest
                    print_day_details_in_process(f"Int. Rate: {interest_rate:,} | day_interest: {day_interest:,} | Balance for Int: {balance_for_interest:,} | Daily Int: {daily_interest:,}")
                    monthly_interest += daily_interest
                    total_interest += daily_interest
                    print_day_details_in_process(f"Daily interest: {format_currency(daily_interest)}")
                    print_day_details_in_process(f"Monthly interest: {format_currency(monthly_interest)}")

                    daily_saved_interest = offset_balance * day_interest
                    monthly_saved_interest += daily_saved_interest
                    total_saved_interest += daily_saved_interest
                    print_day_details_in_process(f"Daily saved interest: {format_currency(daily_saved_interest)}")
                    print_day_details_in_process(f"Monthly saved interest: {format_currency(monthly_saved_interest)}")

                    # Daily Totals
                    today_totals = {
                        'Date': tx_date.strftime(TRANSACTIONS_DATE_FORMAT),
                        'Mortgage': str(mortgage_balance * -1),
                        'Offset': str(offset_balance),
                        'Daily interest': str(daily_interest),
                        'Monthly interest': str(monthly_interest),
                        'Total interest': str(total_interest),
                        'Monthly saved interest': str(monthly_saved_interest),
                        'Total saved interest': str(total_saved_interest),
                        'Monthly fee': str(MONTHLY_FEE) if tx_date in interest_dates else ''
                    }
                    daily_totals.append(today_totals)
                else:
                    print('MORTGAGE PAID OFF!')
                    self.__end_date = tx_date
                    print('\n')
                    print(f"Mortgage end date: {format_date(self.__end_date)}")
                    break
            
            # Print mortgage details for the last day of the past transactions
            if tx_date == last_tx_date:
                print("-"*50)
                print(f'Total paid interest at {tx_date}: {format_currency(total_interest)}')
                print("Simulation of future till the mortgage is paid off!")
                print("-"*50)

            tx_date += timedelta(days=1)
