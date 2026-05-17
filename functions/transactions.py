from .constants import *

def get_day_subtotals(day_transactions:list) -> tuple:
    day_mortgage_subtotal = 0
    day_offset_subtotal = 0
    for tx in day_transactions:
        if tx.get_source() == MORTGAGE:
            day_mortgage_subtotal += tx.get_amount()
        elif tx.get_source() == OFFSET:
            day_offset_subtotal += tx.get_amount()
        else:
            raise("Transaction doesn't have a source defined.")
    # print(f"Mortgage subtotal: {get_number_as_string(day_mortgage_subtotal)} | Offset subtotal: {get_number_as_string(day_offset_subtotal)}")
    return day_mortgage_subtotal, day_offset_subtotal

log_lines = []

def print_day_details_in_process(msg:str, print_this=False):
    if PRINT_MSG or print_this:
        print(msg)
    log_lines.append(msg)
