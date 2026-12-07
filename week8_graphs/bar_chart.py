import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [1200, 1500, 1800, 1700, 2000]

colors = ["red", "blue", "green", "orange", "purple"]

bars = plt.bar(months, sales, color= colors)

plt.title("Monthly Shop Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.bar_label(bars, padding=3)
plt.ylim(0, 2300)

plt.show()
