import pandas as pd

df = pd.read_csv("data/job_market_data.csv")

# preview data
#preview_dataset = df.head(10)
#print(preview_dataset)

# dataset dims
#dataset_dims = df.shape
#print(dataset_dims) # 200 rows 8 columns

# datasetr overview 
#dataset_overview = df.info()
#print(dataset_overview)

#stat summary
#dataset_summary = df.describe()
#print(dataset_summary)

#checking for missing values
#missing_values = df.isna().sum()
#print(missing_values)

# to found any duplicate rows
#duplicate_df = df.duplicated()
#print(duplicate_df)

# count duplicated rows
#count_duplicated_rows = df.duplicated().sum()
#print(count_duplicated_rows)

#unique value for location needs to be investigate
location_value = df["location"].unique()
#print(location_value)

#unique value for work_type consisent
#work_type_value = df["work_type"].unique()
#print(work_type_value)
#unique value for experience consisent

#experience_value = df["experience"].unique()
#print(experience_value)

# founding all rows with the Remote 
location_remote_count = df[df["location"].str.contains("Remote")]
count_remote = len(location_remote_count)
print(count_remote)