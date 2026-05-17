import calendar
from datetime import datetime, date, timedelta

def get_month_last_weekday(year:int, month:int) -> date:
    """
    Returns the last working day of a given month and year.
    """
    # Get the last month of the day
    last_month_day = calendar.monthrange(year, month)[1]
    last_day = date(year, month, last_month_day)
    # print(last_day.weekday(), calendar.day_name[last_day.weekday()])

    # Loops backwards while the last day is on the weekend and till a weekday is found
    while last_day.weekday() > 4:               # 0: Monday, 4: Friday
        last_day -= timedelta(days=1)
    
    # TODO: Add list with Victoria public holidays that are in Friday or Monday or even in the middle of the week. Mayve merge both conditions
    if last_day == date(2024, 3, 29):               # Special scenario: Public holiday in Victoria (March 29 2024)
        last_day -= timedelta(days=1)
    
    return last_day
