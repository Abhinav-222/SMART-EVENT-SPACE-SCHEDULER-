import matplotlib.pyplot as plt
import pandas as pd

def plot_graph(bookings):
    if not bookings:
        print("No data")
        return

    df = pd.DataFrame(bookings)

    trend = df.groupby("date").size()

    plt.plot(trend.index, trend.values, marker='o')
    plt.xlabel("Date")
    plt.ylabel("Number of Bookings")
    plt.title("Booking Trend Over Time")
    plt.grid()
    plt.show()