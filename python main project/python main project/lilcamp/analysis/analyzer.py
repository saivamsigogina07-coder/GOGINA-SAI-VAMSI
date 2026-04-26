import pandas as pd
def generate_report(data):
    if not data:
        print("No data available.")
        return
    df = pd.DataFrame(data)
    print("\n===== ANALYTICS REPORT =====")
    # Total items
    print("Total Items:", len(df))
    # Lost vs Found
    print("\nLost vs Found:")
    print(df["status"].value_counts())
    # Category-wise count
    print("\nCategory Distribution:")
    print(df["category"].value_counts())
    # Location-wise count
    print("\nLocation Distribution:")
    print(df["location"].value_counts())
    # Most common item
    print("\nMost Frequent Item:")
    print(df["name"].value_counts().head(3))