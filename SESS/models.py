class Record:
    def __init__(self, id):
        self.id = id


class Event(Record):
    def __init__(self, eid, name, date, start, end):
        super().__init__(eid)
        self.name = name
        self.date = date
        self.start = start
        self.end = end


class Room(Record):
    def __init__(self, rid, name, cap):
        super().__init__(rid)
        self.name = name
        self.cap = cap