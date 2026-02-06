import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("quotes_data.csv")

# Add new column: Quote length
df['Quote_Length'] = df['Quote'].apply(len)

# 1️⃣ Bar Chart: Top 10 authors by number of quotes
top_authors = df['Author'].value_counts().head(10)

plt.figure()
top_authors.plot(kind='bar')
plt.title("Top 10 Authors by Number of Quotes")
plt.xlabel("Author")
plt.ylabel("Number of Quotes")
plt.show()

# 2️⃣ Histogram: Quote length distribution
plt.figure()
sns.histplot(df['Quote_Length'], bins=20)
plt.title("Distribution of Quote Lengths")
plt.xlabel("Quote Length")
plt.ylabel("Frequency")
plt.show()

# 3️⃣ Box Plot: Quote length spread
plt.figure()
sns.boxplot(x=df['Quote_Length'])
plt.title("Quote Length Spread")
plt.xlabel("Quote Length")
plt.show()
