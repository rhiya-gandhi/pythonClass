import pandas as pd
import numpy as np
import seaborn as sns
tips = sns.load_dataset("tips")
print(tips.head())
tips.info()

# 1. Display the first 10 rows of the dataset.
print(tips.head(10))

# [ ] 2. Find the number of rows and columns.
print(tips.shape)
# [ ] 3. Display all column names.
print(tips.columns)
# [ ] 4. Extract total_bill and tip as separate NumPy arrays.
tot_bill = tips['total_bill'].to_numpy()
tip = tips['tip'].to_numpy()
print(tot_bill[:10])
print(tip[:10])
# [ ] 5. Find missing values in every column.
missing_values = tips.isna()
cnt =tips.isna().sum()
print(cnt)
# [ ] 6. Fill missing values in tip using its median.
tips['tip']= tips['tip'].fillna(tips['tip'].median())
print(tips['tip'])
# [ ] 7. Calculate tip percentage using tip and total_bill.
# [ ] 8. Rank customers according to tip percentage, highest first.
# [ ] 9. Display the top 5 customers by tip percentage.
tips['percentage_tip'] = (tips['tip']/tips['total_bill'])*100
tips['rankper'] = tips['percentage_tip'].rank(ascending = False)
print(tips[['rankper','percentage_tip']].head())
print(tips.sort_values(by='rankper')[['total_bill','tip','percentage_tip','rankper']].head(5))
# [ ] 10. Find the average total_bill and average tip.
tips['avg_tot_bill']= tips['total_bill'].mean()
print(tips['avg_tot_bill'])
tips['tipp'] = tips['tip'].mean()
print(tips['tipp'])
# [ ] 11. Filter customers whose total_bill is greater than 30.
cust = tips[tips['total_bill'] > 10]
print(cust)
#12scatter diagram
import matplotlib.pyplot as plt
plt.figure(figsize=(8,4))
plt.scatter(tips['total_bill'],tips['tip'])
plt.title('compare tip and bill')
plt.xlabel('total-bill')
plt.ylabel('tip')
plt.grid(True)
plt.show()