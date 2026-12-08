import csv

def update_event_details(event_id):
    open_file = open("db.csv", "r")
    file = csv.DictReader(open_file)
    update_file = []
    for r in file:
        row = {'EventID': r["EventID"],
           'EventName': r["EventName"],
           'Category': r["Category"],
           'Date': r["Date"],
           'Time': r["Time"],
           'Location': r["Location"],
           'Capacity': r["Capacity"],
           'AvailableSpaces': int(r["AvailableSpaces"]) - 1 if r['EventID'] == event_id else r["AvailableSpaces"],
           'Fee': r["Fee"],
           'Organiser': r["Organiser"],
           'Description': r["Description"]}
        update_file.append(row)
    open_file.close()
    open_file = open("db.csv", "w", newline='')
    headers = ['EventID', 'EventName', 'Category', 'Date', 'Time', 'Location',  'Capacity', 'AvailableSpaces', 'Fee', 'Organiser', 'Description']
    data = csv.DictWriter(open_file, delimiter=',', fieldnames=headers)
    data.writerow(dict((heads, heads) for heads in headers))
    data.writerows(update_file)

#update_event_details("E012")
