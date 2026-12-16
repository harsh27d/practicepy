sales = np.array([
    [100, 120, 150, 130, 160],
    [80, 95, 84, 57, 69],
    [200, 250, 156, 270, 203]
])

products = np.array(["laptop", "headphones", "mobiles"])

tot_sales = sales.sum(axis=1)
print("Sales per product:", tot_sales)

day = sales.sum(axis=0)
print("Sales per day:", day)

avg = sales.mean(axis=0)
print("Average sales per day:", avg)

print("Best selling product:", products[np.argmax(tot_sales)])