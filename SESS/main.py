from scheduler import Scheduler
from file_handler import load_events, load_rooms, save_csv
from charts import plot_graph

s = Scheduler()

# Load CSV input
s.events = load_events()
s.rooms = load_rooms()

while True:
    print("\n--- MENU ---")
    print("1 View Events")
    print("2 View Rooms")
    print("3 Book Room")
    print("4 View Bookings")
    print("5 Save CSV")
    print("6 Show Graph")
    print("7 Show Stats")
    print("8 Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        print("\nEVENTS:")
        for e in s.events.values():
            print(e.id, e.name, e.date, e.start, e.end)

    elif ch == "2":
        print("\nROOMS:")
        for r in s.rooms.values():
            print(r.id, r.name, r.cap)

    elif ch == "3":
        eid = input("Enter Event ID: ")
        rid = input("Enter Room ID: ")
        s.book_room(eid, rid)

    elif ch == "4":
        print("\nBOOKINGS:")
        for b in s.bookings:
            print(b)

    elif ch == "5":
        save_csv(s.bookings)

    elif ch == "6":
        plot_graph(s.bookings)

    elif ch == "7":
        s.stats()

    elif ch == "8":
        break

    else:
        print("Invalid Choice")