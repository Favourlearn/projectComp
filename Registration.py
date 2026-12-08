
from sort_by_category import sort_events_by_category
from write_data import update_event_details

pending_picks = []
def add_event_registration(event):
    while True:
        option = input("Would you like to register for this event? y/n?: ").strip().lower()
        if option == "y":
            spaces_left = int(event.availablespaces)
            event_fee = int(event.fee)
            if spaces_left <= 0:
                print("Event is full!")
            elif event.ID in pending_picks:
                print("Its already picked!")
            else:
                if event_fee == 0:
                    print(f"Added {event.ID} {event.name} Free! | Spaces left: {spaces_left - 1}")
                else:
                    print(f"Added {event.ID} {event.name} | Fee: £{event_fee:.2f} | Spaces left: {spaces_left - 1}")
                update_event_details(event.ID)
                pending_picks.append(event.ID)
            return
        elif option == "n":
           return
        else:
            print("Input y or n.")
   
 


