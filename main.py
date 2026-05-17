from datetime import datetime

from classes.Mortgage import Mortgage

mortgage = Mortgage(575000, "AUD", datetime(2024,3,6), 30, 8, 0.0629)
mortgage.get_mortgage_info()
