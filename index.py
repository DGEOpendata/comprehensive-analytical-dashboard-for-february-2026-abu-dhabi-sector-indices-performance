python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
dataset_path = 'Indices_Summary_FEB_2026.csv'
data = pd.read_csv(dataset_path)

# Data Preprocessing
data['Date'] = pd.to_datetime(data['Date'])
data.set_index('Date', inplace=True)

# Example: Visualize FADX15 Daily Performance
fadx15_data = data[['Date', 'FADX15_Open', 'FADX15_High', 'FADX15_Low', 'FADX15_Close']]

plt.figure(figsize=(14, 7))
plt.plot(fadx15_data.index, fadx15_data['FADX15_Close'], label='Closing Price', marker='o', color='blue')
plt.fill_between(fadx15_data.index, fadx15_data['FADX15_Low'], fadx15_data['FADX15_High'], color='lightblue', alpha=0.5)
plt.title('FADX15 Daily Performance - February 2026')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()
plt.grid(True)
plt.show()

# Example: Calculate daily percentage change for FADX15
fadx15_data['FADX15_Daily_Percent_Change'] = fadx15_data['FADX15_Close'].pct_change() * 100

plt.figure(figsize=(14, 7))
sns.barplot(x=fadx15_data.index, y=fadx15_data['FADX15_Daily_Percent_Change'], color='orange')
plt.title('FADX15 Daily Percentage Change - February 2026')
plt.xlabel('Date')
plt.ylabel('Daily % Change')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# Example: Export processed data to a new CSV
fadx15_data.to_csv('Processed_FADX15_FEB_2026.csv')
