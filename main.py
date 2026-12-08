from sort_by_category import sort_events_by_category
from Event import Event
from Registration import add_event_registration


event_categories = sort_events_by_category()

def main():
    if not event_categories:
        print("No event data. Exiting porgram")
        return
    while True:
        print("\n=== University Event Registration System ===")
        print("1. View Available Categories")
        print("2. View Events within a Category")
        print("3. Exit")

        number = input("Enter a number(1-3): ").strip()

        if number == '1':
            view_available_categories()
        elif number == '2':
            display_events_by_category()
        elif number == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid number. Please enter a number between 1 and 3.")


                
def display_events_by_category():
    category = input("Enter Category name: ").strip().lower()
    if category in event_categories:
        print(f"\nEvents in {category}:")
        index = 1
        for event_id, details in event_categories[category].items():
            print(f"{index}. [{event_id}] | {details['EventName']}")
            index += 1
        view_event_details(category)
    else:
        print("Category not found.")
                
                    
def view_event_details(category):
    while True:
        again = "y"
        while again == "y":
            num = int(input("To view event details, enter number: ").strip())
            if num > 0 and num <= len(event_categories[category]):
                event_id = list(event_categories[category].keys())[num-1]
                details  = event_categories[category][event_id]
                event = Event(details['EventID'], details['EventName'], details['Category'], details['Date'], details['Time'], details['Location'], details['Organiser'], details['Capacity'], details['AvailableSpaces'], details['Fee'], details['Description'])
                print(event)
                add_event_registration(event)
            else:
                print("Number not found")
            again = input(f"Do you want to view details of another event in {category} category?y/n? ").lower()
            if again == "n":
                return
    


def view_available_categories():
    print("\nAvailable Categories:")
    for category in event_categories.keys():
        print(f"-{category}")

main()
   
