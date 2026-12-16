sales = [3600, 2800, 5100]
big = []
for s in sales:
    if s > 3500:
        big.append(s * 1.13)
        print(len(big), round(big[0]))

prices = [80, 150, 220, 95, 400]
with_vat = []
for p in prices:
    if p > 100:
        with_vat.append(round(p * 1.13, 2))
print(with_vat)
with_vat = [round(p * 1.13, 2)
            for p in prices if p > 100]
print(with_vat)

names = [" ram", "Sita", "hari"]
clean = [n.strip().title() for n in names]
text_qty = ["12", "5", "30"]
qty = [int(q) for q in text_qty]
squares = [n ** 2 for n in range(1, 6)]
print(clean, qty, squares)

marks = [45, 82, 67, 91, 38]
passed = [m for m in marks if m >= 40]
orders = [450, 1200, 300, 1200, 800]
big = [o for o in orders if o>= 500]

words = ["momo", "", "tea", " "]
non_blank = [w for w in words if w.strip()]
print (passed, big, non_blank)
big_with_vat = [round(o * 1.13) for o in orders if o >= 500]
print(big_with_vat)

emails = ["Sita@Gmail.com", "", "ram@ktm.np"]
clean = [e.lower() for e in emails if "@" in e]
print(clean)
results = ["Pass" if m>= 40 else "Fail" for m in marks]
print(results)
capped = [m if m <= 90 else 90 for m in marks]
print(capped)

days = ["Sun", "Mon", "Tue", "Wed"]
pairs = list(zip(days, sales))
print(pairs[0], len(pairs))

menu = {"tea": 30, "momo": 180, "lassi": 90}
menu_vat = {item: round(p * 1.13, 2) for item, p in menu.items()}
print(menu_vat)

days = ["Sun", "Mon", "Tue"]
sales = [3600, 4200, 3900]
by_day = {d: s for d, s in zip(days, sales)}
print(by_day["Mon"])

prices = {"sugar": 110, "rice": 95, "oil": 290, "ghee": 960}

expensive = {k: v for k, v in prices.items() if v > 200}
flipped = {v: k for k, v in prices.items()}
upper = {k.upper(): v for k, v in prices.items()}
print(expensive)
print(flipped[95], list(upper)[:2])

rows =[" Kathmandu", "lalitpur", "KATHMANDU", "pokhara", "lalitpur"]
districts = {r.strip().title() for r in rows}
print(sorted(districts), len(districts))

orders = [450, 1200, 300, 1200, 800]
total_big = sum(o for o in orders if o >= 500)
most = max(o * 1.13 for o in orders)
print(total_big, round(most))

amounts = [3600, 4200, -50, 3900]
print(any(a < 0 for a in amounts)) #any negative?
print(all(a > 0 for a in amounts)) #all positive?

rows = [{"amount": 3600}, {"amount": None}]
print(all(r["amount"] is not None for r in rows))

week_by_branch = [[3600, 4200], [5200, 2900], [4100]]
all_sales = [s for branch in week_by_branch for s in branch]
print(all_sales, sum(all_sales))

# same as:
all_sales = []
for branch in week_by_branch:
    for s in branch:
        all_sales.append(s)

sales = [
    {"branch": "Baneshwor", "item": "Tea", "amount": 3600},
    {"branch": "Lalitpur", "item": "Momo", "amount": 5200},
    {"branch": "Baneshwor", "item": "Momo", "amount": 4800},
]
amounts = [r["amount"] for r in sales]
Baneshwor = [r for r in sales if r["branch"] == "Baneshwor"]
print(amounts, len(Baneshwor))

raw = [" ram, 1200", "SITA,  850", "", "hari,abc", "Gita, 400 "]
rows = [r for r in raw if r.strip()]
pairs = [r.split(",") for r in rows]
clean = [(n.strip().title(), a.strip()) for n, a in pairs]
valid = [(n, int(a)) for n, a in clean if a.isdigit()]
print(valid)
print("dropped:", len(raw) - len(valid))

def add_vat(p):
    return p * 1.13
add_vat2 = lambda p: p * 1.13 
print(add_vat(100), add_vat2(100))

sales = [
    {"branch": "Baneshwor", "amount": 3600}, 
    {"branch": "Lalitpur", "amount": 5200},
    {"branch": "Bhaktapur", "amount": 4800},
]
top = sorted(sales, key=lambda r: r["amount"], reverse=True)
print([r["branch"] for r in top[:2]])
print(sorted(["momo", "Tea", "chowmein"], key=str.lower))

days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
sales = [3600, 4200, 3900, 5100, 6400, 7200, 2800]
best = max(zip(days, sales), key=lambda pair: pair[1])
worst = min(zip(days, sales), key=lambda pair: pair[1])
print(best, worst)
out = []
for n in range(1, 11):
    out.append(n*n)
print(out)

names =["ram", "", "sita"]
upper_names = [n.strip().upper() for n in names if n.strip()]
print(upper_names)
prices = [300, 650, 900, 120]
with_discount = [round(p * .9, 2) for p in prices if p > 500]
print(with_discount)
items = {"tea", "momo", "lassi"}
lengths = {}
for item in items:
    lengths [item] = len(item)
print(lengths)
nums = [3, -1, 4, -1, 5]
out = [n * 2 if n > 0 else 0 for n in nums]
print(sum(out), len(out))
orders = [("tea", 30), ("momo", 180), ("tea", 35)]
last_price = {item: p for item, p in orders}
print(last_price)