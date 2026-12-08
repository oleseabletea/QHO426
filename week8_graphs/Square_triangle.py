import matplotlib.pyplot as plt

def square ():
    x = [1, 6, 6, 1, 1]
    y = [1, 1, 6, 6, 1]
    plt.plot(x, y, color='red', linestyle="-", marker="o")

def triangle():
    x = [2, 3.5, 5, 2]
    y = [2, 5, 2, 2]
    plt.plot(x, y, color='blue', linestyle=":", marker="s")

square()
triangle()
plt.show()
