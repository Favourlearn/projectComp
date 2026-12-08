
class Event:
    def __init__(
        self,
        eventID,
        eventName,
        category,
        date,
        time,
        location,
        organiser,
        capacity,
        availablespaces,
        fee,
        description):
        self.eventID = eventID
        self.eventName = eventName
        self.category = category
        self.date = date
        self.time = time
        self.location = location
        self.organiser = organiser
        self.capacity = capacity
        self.availablespaces = availablespaces
        self.fee = fee
        self.description = description

    def __str__(self):
        return 'Event Name:' + self.eventName + ' | Date:' + self.date + ' | Time:' + self.time + '\nLocation:' + self.location + ' | Organiser:' + self.organiser + ' | Capacity:' + self.capacity + '\nAvailable Spaces:' + self.availablespaces + ' | Fee:£' + self.fee + '\nDescription:' + self.description
