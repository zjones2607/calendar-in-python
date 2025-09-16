import calendar
from datetime import datetime

# Calendar
def print_month_calendar(year, month):
    # Create a TextCalendar instance
    cal = calendar.TextCalendar(calendar.SUNDAY)
    # Format the month's calendar as a multi-line string
    month_str = cal.formatmonth(year, month)
    print(month_str)

def print_today_date():
    today = datetime.now()
    print(f"Today's date is: {today.strftime('%Y-%m-%d')}")

# Example usage:
if __name__ == "__main__":
    year = 2025
    month = 9
    print_month_calendar(year, month)
    print_today_date()