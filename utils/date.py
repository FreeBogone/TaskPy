# date util functions 
from datetime import date, datetime, timedelta

# function to get TODAYS date in the same format that the days folder will use - ex. 2025_09_27 (YYYY_MM_DD)
def get_today_iso_underscored(): 
    return date.today().strftime("%Y_%m_%d")

# function to get YESTERDAYS date in the same format that the days folder will use - ex. 2025_09_27 (YYYY_MM_DD)
def get_yesterday_iso_underscored(): 
    yesterday = date.today() - timedelta(days=1)
    return yesterday.strftime("%Y_%m_%d")

# function to get TODAYS date in compact format - ex. 20260211 (YYYYMMDD)
def get_today_compact():
    return date.today().strftime("%Y%m%d")

# function to get a date N days ago in compact format - ex. 20260204 (YYYYMMDD)
def get_previous_date_compact(days_ago):
    previous_date = date.today() - timedelta(days=days_ago)
    return previous_date.strftime("%Y%m%d")