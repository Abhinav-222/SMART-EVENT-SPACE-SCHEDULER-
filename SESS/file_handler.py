import pandas as pd
from models import Event, Room

def load_events():
    try:
        df = pd.read_csv("events.csv")
        events = {}

        for _, row in df.iterrows():
            e = Event(row["eid"], row["name"], row["date"], row["start"], row["end"])
            events[row["eid"]] = e

        return events
    except:
        return {}


def load_rooms():
    try:
        df = pd.read_csv("rooms.csv")
        rooms = {}

        for _, row in df.iterrows():
            r = Room(row["rid"], row["name"], row["cap"])
            rooms[row["rid"]] = r

        return rooms
    except:
        return {}


def save_csv(data):
    df = pd.DataFrame(data)
    df.to_csv("bookings.csv", index=False)
    print("Saved to bookings.csv")