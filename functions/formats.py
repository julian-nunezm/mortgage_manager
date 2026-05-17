from datetime import date

def format_date(date:date) -> str:
    return f"{date:%d %B %Y}"

def format_number(number:int) -> str:
    return f"{number:,}"

def format_currency(amount:float, currency:str = None) -> str:
    formatted_amount = f"${amount:,.2f}"
    return f"{formatted_amount} ({currency})" if currency else formatted_amount

def format_percentage(number:float) -> str:
    return f"{number:.2%}"