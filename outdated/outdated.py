months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    while True:
        date = input("date: ").strip()
        try:
            if "/" in date:
                month, day, year = date.split("/")
                month = int(month)
            else:
                if "," in date:
                    date= date.replace(",", "")
                    month, day, year = date.split(" ")
                    month = month.title()
                    month = months.index(month) + 1
                else:
                    raise ValueError
            day = int(day)
            year = int(year)
            if (1 <= day <= 31) and (1 <= month <= 12):
                break
        except ValueError:
            pass
    print(f"{year}-{month:02}-{day:02}")
main()
