transactions = ["TX101", "TX102", "TX103", "TX104", "TX105", "TX106", "TX107", "TX108"]

print(f"First 3 transactions {transactions[:3]}")
print(f"Last 3 transactions {transactions[-3:]}")

print(f"Transactions from TX103 to TX106 {transactions[2:6]}")
print(f"Every other transactions {transactions[::2]}")
print(f"Reverse Copy of the List {transactions[::-1]}")
