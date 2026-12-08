from read_data import get_event_data

def sort_events_by_category():
    category_sort = {}

    for row in get_event_data():
        event_id = row['EventID']
        event_category = row['Category'].lower()

        if event_category not in category_sort:
            category_sort[event_category] = {}
        
        category_sort[event_category][event_id] = row 
    return category_sort



if __name__ == '__main__':
    print(sort_events_by_category()) 
