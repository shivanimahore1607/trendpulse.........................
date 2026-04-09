# task3_analysis.py
import pandas as pd
import numpy as np

# 1️ Load and explore data
data = pd.read_csv("data/trends_clean.csv")
print("Data loaded. Shape:", data.shape)
print("First 5 rows:")
print(data.head())

# Average score and number of comments
avg_score = data['score'].mean()
avg_comments = data['num_comments'].mean()
print("\nAverage score:", int(avg_score))
print("Average comments:", int(avg_comments))

# 2️ NumPy statistics
scores = data['score'].to_numpy()
print("\n--- Score statistics ---")
print("Mean:", int(np.mean(scores)))
print("Median:", int(np.median(scores)))
print("Standard deviation:", int(np.std(scores)))
print("Max score:", np.max(scores))
print("Min score:", np.min(scores))

# Most common category
category_counts = data['category'].value_counts()
top_category = category_counts.idxmax()
print("\nCategory with most stories:", top_category, "(", category_counts.max(), "stories)")

# Story with most comments
idx_most_comments = data['num_comments'].idxmax()
print("Story with most comments:", data.loc[idx_most_comments, 'title'], "-", data.loc[idx_most_comments, 'num_comments'], "comments")

# 3️ Add new columns
data['engagement'] = data['num_comments'] / (data['score'] + 1)
data['is_popular'] = data['score'] > avg_score

# 4️ Save the updated DataFrame
data.to_csv("data/trends_analysed.csv", index=False)
print("\nSaved trends_analysed.csv successfully!")