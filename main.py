import json
# ცარიელი სია, სადაც შემდგომ შევინახავთ ხარჯებს
expenses = []
# ხარჯების დამატების ფუნქცია
def add_expense(expenses, name, amount, category) :
    # ლექსიკონი ერთი ხარჯისთვის
    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }
    # ლექსიკონის დამატება ხარჯების სიაში
    expenses.append(expense)
#კატეგორიის მიხედვით ანაწილებს ხარჯებს
def total_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
    return totals
# ციკლი, რომელიც მომხმარებელს მისცემს საშუალებას შეიყვანოს რამდენიც სურს იმდენი ხარჯი
while True:
    inputname = input("შეიყვანეთ პროდუქტის სახელი: ")
    # დასრულების ჩაწერის შემდეგ სრულდება ციკლი და სიაში ინახება ჩაწერილი ხარჯები
    if inputname == "დასრულება":
        break
    inputcategory = input("შეიყვანეთ პროდუქტის კატეგორია: ")

    inputamount = float(input("შეიყვანეთ დახარჯული თანხა: "))

    # შევსებული ხარჯების ლისტში დამატების ფუნქციის გამოძახება
    add_expense(expenses, inputname, inputamount, inputcategory)
    print(f"ხარჯი დაემატა ხარჯების ლისტში: {inputname}, {inputamount}, {inputcategory}")

