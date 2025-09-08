import matplotlib.pyplot as plt

def income_chart(incomes):
    sources = [i.source for i in incomes]
    amounts = [i.amount for i in incomes]

    plt.bar(sources, amounts)
    plt.title("Income by Source")
    plt.xlabel("Source")
    plt.ylabel("Amount")
    plt.show()

def expense_chart(expenses):
    categories = [e.category for e in expenses]
    amounts = [e.amount for e in expenses]

    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expenses by Category")
    plt.show()
