#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt


# In[21]:


df = pd.read_csv('C:/Users/Sneha Gangapuram/Downloads/IPL_Sold_players_2013_23.csv')


# In[22]:


df['Amount'] = df['Price'].str.replace(',','').astype(float)


# In[23]:


df23 = df[df['Season']==2023]


# In[24]:


budget = df23.nsmallest(5,'Amount')


# In[25]:


expensive = df23.nlargest(5,'Amount')


# In[26]:


team_spend = df23.groupby('Team')['Amount'].sum()


# In[28]:


plt.figure(figsize=(10,6))


# In[29]:


team_spend.plot(kind='bar')


# In[30]:


plt.xlabel("Team")
plt.ylabel("Total Spend")
plt.title("Total Spend per Team 2023")
plt.tight_layout()
plt.show()


# In[31]:


unsold_total=0
unsold_bowlers_total=0
base_range=(None,None)


# In[34]:


print(budget)
print("----------------------------------------------\n")
print(expensive)
print("----------------------------------------------\n")
print(unsold_total, unsold_bowlers_total, base_range)


# In[ ]:





# In[ ]:




