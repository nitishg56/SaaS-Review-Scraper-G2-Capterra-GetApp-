from datetime import datetime

def is_within_range(date_str, start, end):
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    return start <= date_obj <= end
