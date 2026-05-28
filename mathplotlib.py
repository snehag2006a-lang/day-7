import matplotlib.pyplot as plt
import numpy as np

# ---------------- 1. LINE CHART ----------------
x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

plt.plot(x, y)
plt.title("Line Chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()


# ---------------- 2. BAR CHART ----------------
days = ['Mon', 'Tue', 'Wed', 'Thu']
sales = [100, 150, 200, 170]

plt.bar(days, sales)
plt.title("Bar Chart")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.show()


# ---------------- 3. HISTOGRAM ----------------
data = [10, 20, 20, 30, 30, 30, 40, 50]

plt.hist(data)
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()


# ---------------- 4. SCATTER PLOT ----------------
x = [1, 2, 3, 4, 5]
y = [5, 7, 8, 10, 12]

plt.scatter(x, y)
plt.title("Scatter Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()


# ---------------- 5. PIE CHART ----------------
cars = ['Audi', 'BMW', 'Ford', 'Tesla']
values = [23, 17, 35, 25]

plt.pie(values, labels=cars, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()


# ---------------- 6. BOX PLOT ----------------
data = [
    [10, 12, 14, 15, 18, 20, 22],
    [8, 9, 11, 13, 17, 19, 21],
    [14, 16, 18, 20, 23, 25, 27]
]

plt.boxplot(data)

plt.title("Box Plot")
plt.xlabel("Groups")
plt.ylabel("Values")

plt.show()


# ---------------- 7. HEATMAP ----------------
np.random.seed(0)

data = np.random.rand(10, 10)

plt.imshow(data, cmap='viridis', interpolation='nearest')
plt.colorbar()

plt.title("Heatmap")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.show()