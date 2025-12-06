from datetime import datetime # needed at the top of your file

def format_date(date_string): 
    # date_string looks like: "December 6, 2025"
    dt = datetime.strptime(date_string, "%B %d, %Y")
    return dt.strftime("%Y-%m-%d")

if __name__ == "__main__":
    print(format_date("December 6, 2025"))