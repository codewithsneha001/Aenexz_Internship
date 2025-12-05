#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('C:/Users/Sneha Gangapuram/Downloads/IPL_2023-22_Sold_Players.csv')

# clean price
df['Amount'] = df['Price'].str.replace(',','').astype(float)

df23 = df[df['Season']==2023]

budget = df23.nsmallest(5,'Amount')
expensive = df23.nlargest(5,'Amount')

team_spend = df23.groupby('Team')['Amount'].sum()
plt.figure(figsize=(10,6))
team_spend.plot(kind='bar')
plt.xlabel("Team")
plt.ylabel("Total Spend")
plt.title("Total Spend per Team 2023")
plt.tight_layout()
plt.show()

unsold_total=0
unsold_bowlers_total=0
base_range=(None,None)

budget, expensive, unsold_total, unsold_bowlers_total, base_range


# In[ ]:




