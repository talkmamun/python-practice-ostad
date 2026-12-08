
from fetcher import fetch_url, get_rate

data = fetch_url("https://open.er-api.com/v6/latest/USD")

print("Data(raw): ", data, "\n\n")

#items = list(data.items())

items = dict(data["rates"].items())

print("\n\nitems rates rate:\n", items)


print("\n\nShow only rate:\n")

no_of_items=5
for i in range(0, len(items), no_of_items):
       
       row = items[i:i+no_of_items]

       line = "".join(f"{k}:{v.title()}".ljust(24) for k, v in row)
       #line = "".join(f"{k}:{v}".ljust(24) for k, v in row)

       print(line.rstrip())

print("\nConversion rate for USD to ... ")

print("Rate for BDT/Bangladesh   : ", get_rate(data, "BDT"),"")
print("Rate for IRR/Iran         : ", get_rate(data, "IRR"),"\n")
print("Rate for CNY/China        : ", get_rate(data, "CNY"),"")
print("Rate for Rub/Russia       : ", get_rate(data, "RUB"),"\n")

print("Rate for AUD/Australia         : ", get_rate(data, "AUD"),"")
print("Rate for Canadian dollar (CAD) : ", get_rate(data, "CAD"),"\n")
print("Rate for Germany: Euro (EUR)   : ", get_rate(data, "EUR"),"")
print("Rate for British pound (GBP)   : ", get_rate(data, "GBP"),"\n")

