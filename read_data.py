import csv

events_file = "db.csv"
def get_event_data():
    try:
        with open(events_file, mode='r') as csv_file:
            csv_reader = csv.DictReader(csv_file)
            return list(csv_reader)
    except FileNotFoundError:
        print("Error! The file does not exist")
        return[]
    
def print_event_data():
    line_count = 0
    for row in get_event_data():
        if line_count == 0:
            print(f'{row.keys()}')
            line_count += 1
        print(f'\t{row["EventID"]},{row["EventName"]},{row["Category"]},{row["Date"]},{row["Time"]},{row["Location"]},{row["Capacity"]},{row["AvailableSpaces"]},{row["Fee"]},{row["Organiser"]},{row["Description"]}')
        line_count += 1
    print(f'Processed {line_count} lines.')
#print_event_data()
#print(get_event_data())
