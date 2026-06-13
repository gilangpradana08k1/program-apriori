import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

def run_apriori(data, min_support=0.2, min_confidence=0.5):
    # Mengonversi transaksi ke format DataFrame
    transactions = []
    for row in data:
        transactions.append(row.split(','))

    df = pd.DataFrame(transactions)
    df = df.apply(lambda x: x.str.strip())

    # Encode transaksi
    encoded = pd.get_dummies(df.stack()).groupby(level=0).max()

    # Menjalankan Algoritma Apriori
    frequent_items = apriori(encoded, min_support=min_support, use_colnames=True)
    rules = association_rules(frequent_items, metric="confidence", min_threshold=min_confidence)

    return rules