import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Data Set- Inc5000 Company List_2014.csv")

# Basic info
print("Total Companies:", len(df))
print("Total Revenue:", df['revenue'].sum())

# Top 10 companies by revenue
top_companies = df.nlargest(10, 'revenue')[['company', 'revenue']]
print(top_companies)

# Industry analysis
industry_revenue = df.groupby('industry')['revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
industry_revenue.plot(kind='bar')
plt.title("Top Industries by Revenue")
plt.tight_layout()
plt.savefig("graph1.png")
plt.show()

# State analysis
state_count = df['state_s'].value_counts().head(10)

plt.figure(figsize=(10,5))
state_count.plot(kind='bar')
plt.title("Top States by Number of Companies")
plt.tight_layout()
plt.savefig("graph1.png")
plt.show()

# Growth analysis
top_growth = df.nlargest(10, 'growth')[['company', 'growth']]
print("\nTop Growth Companies:")
print(top_growth)