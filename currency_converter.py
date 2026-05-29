# Simple Currency Converter

rates = {
    "USD": 89,
    "EUR": 97,
    "GBP": 114
}

print("Available currencies: USD, EUR, GBP")

amount = float(input("Enter amount in INR: "))
currency = input("Enter currency to convert into: ").upper()

if currency in rates:
    converted = amount / rates[currency]
    print("Converted Amount:", round(converted, 2), currency)
else:
    print("Invalid currency selected.")