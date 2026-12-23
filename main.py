import pandas as pd

df = pd.read_csv("data/job_market_data.csv")

# preview data
preview_dataset = df.head(10)
#print(preview_dataset)

# dataset dims
dataset_dims = df.shape
#print(dataset_dims) # 200 rows 8 columns

# datasetr overview 
dataset_overview = df.info()
#print(dataset_overview)

#stat summary
dataset_summary = df.describe()
#print(dataset_summary)

#checking for missing values
missing_values = df.isna().sum()
#print(missing_values)

# to found any duplicate rows
duplicate_df = df.duplicated()
print(duplicate_df)

# count duplicated rows
count_duplicated_rows = df.duplicated().sum()
print(count_duplicated_rows)