import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import json


with open('events.json', 'r', encoding='utf-8') as f:
    data_raw = json.load(f)

df = pd.json_normalize(data_raw['events'])

signature_col = df['signature'].fillna('').str.split().str[0]
statistic_df = (signature_col.value_counts()
                .rename_axis('Signature category')
                .reset_index(name='Count'))

print(df.head())
print(df.info())
print(df['signature'].isna().sum())
print(statistic_df)

sns.barplot(data=statistic_df,
            x='Signature category',
            y='Count',
            order=statistic_df['Signature category'])

plt.title("События ИБ")
plt.xlabel("Тип события")
plt.ylabel("Частота в отчете")
plt.show()

