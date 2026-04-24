import numpy as np

class Scheduler:
    def __init__(self):
        self.events = {}
        self.rooms = {}
        self.bookings = []

    def check_conflict(self, e, r):
        for b in self.bookings:
            if b["room"] == r.name and b["date"] == e.date:
                if (e.start < b["end"]) and (e.end > b["start"]):
                    return True
        return False

    def book_room(self, eid, rid):
        if eid not in self.events or rid not in self.rooms:
            print("Invalid ID")
            return

        e = self.events[eid]
        r = self.rooms[rid]

        if self.check_conflict(e, r):
            print("Conflict Detected")
        else:
            self.bookings.append({
                "event": e.name,
                "room": r.name,
                "date": e.date,
                "start": e.start,
                "end": e.end
            })
            print("Room Booked")

    # NumPy Stats
    def stats(self):
        if not self.bookings:
            print("No data")
            return

        arr = np.array([1]*len(self.bookings))
        print("Total Bookings:", np.sum(arr))