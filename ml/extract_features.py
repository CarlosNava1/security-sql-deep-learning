import sqlite3
import pandas as pd

def main():
    conn = sqlite3.connect("security.db")

    query = open("queries/user_features.sql").read()
    df = pd.read_sql_query(query, conn)

    conn.close()

    print(df.head())
    print("\nFeature matrix shape:", df.shape)

    df.to_csv("results/user_features.csv", index=False)
    print("\nFeatures saved to results/user_features.csv")

if __name__ == "__main__":
    main()
