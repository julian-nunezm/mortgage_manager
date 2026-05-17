from datetime import date

from classes.Mortgage import Mortgage


mortgage = Mortgage(575000, "AUD", date(2024,3,6), 30, 8, 0.0629)
mortgage.get_mortgage_info()
mortgage.read_transactions_from_file()
mortgage.process_mortgage()
