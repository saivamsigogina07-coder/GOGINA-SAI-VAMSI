import matplotlib.pyplot as plt
import pandas as pd
def show_charts(data):
    if not data:
        print("No data available.")
        return
    df = pd.DataFrame(data)
    category_counts = df["category"].value_counts()
    plt.figure()
    category_counts.plot(kind="bar")
    plt.title("Items by Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.show()
    status_counts = df["status"].value_counts()
    plt.figure()
    status_counts.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Lost vs Found")
    plt.ylabel("")
    plt.show()