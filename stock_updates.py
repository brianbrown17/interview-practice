
def earlier(date1, date2):
    date1m,date1d = date1.split("/")
    date2m,date2d = date2.split("/")

    if date1m < date2m:
        return True
    elif date1m == date2m:
        if date1d < date2d:
            return True
    return False

def insertSorted(dates, newDate):
    i = 0
    while i < len(dates):
        if earlier(newDate, dates[i]):
            return dates[:i] + [newDate] + dates[i:]
        i+=1
    dates.append(newDate)
    return dates

def main():
    data = {
        "STOCK1": [("05/15", 50), ("05/17", 100), ("05/19", 200)],
        "STOCK2": [("05/15", 300), ("05/19", 200)],
        "STOCK3": [("05/16", 75), ("05/17", 200), ("05/19", 100)],
    }

    dates = []
    totals = {}

    key_index = 0
    for k,v in data.items():
        if v[0] not in totals:
            totals[v[0]] = [0]*len(data)

        totals[v[0]][key_index] = v[1]

        if v[0] not in dates:
            dates = insertSorted(dates, v[0])  
        key_index += 1

    last = [0]*len(data)
    for i in dates:
        total = 0
        for j in range(len(totals[i])):
            if totals[i][j] == 0:
                total += int(last[j])
            else:
                total += totals[i][j]
        last = totals[i]
        totals[i] = total

    print(totals)
                   
if __name__ == "__main__":
    main()