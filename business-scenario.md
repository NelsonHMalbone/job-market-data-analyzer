1. Your business assignment
From: Management
To: Data Analyst
Project: Job Market Analysis
Priority: Business Intelligence
The business scenario
Our company is evaluating the current job market to better understand employment opportunities and hiring trends.

Management has noticed that job requirements are changing. Certain technical skills are becoming more desirable, salary expectations vary considerably between positions, and employers are looking for different combinations of qualifications.

We have collected a job market dataset containing job listings and related information.

Management wants you to investigate this data and provide actionable insights.

2. What management wants to know
Your assignment is to investigate five key business questions:

#	Business question
1	Which job titles are most common?
2	Which skills are most in demand?
3	How do salaries vary across job titles?
4	Which industries offer the highest salaries?
5	What patterns can we identify in the job market?
These are our initial objectives. You may discover additional questions during your investigation.

3. Project expectations
Your final deliverables will include:
- Cleaned and prepared dataset.
- Exploratory data analysis (EDA).
- Meaningful statistical findings.
- Data visualizations.
- Written business insights.
- Final recommendations to management.

4. Your first assignment: Data familiarization
## Task 01
 Inspect the dataset

Before writing analysis code, I want you to understand what you've been given.

Your first responsibilities:
1. Open your job-market-data-analyzer project in VS Code.
2. Locate the CSV files inside your data folder.
3. Identify how many CSV files are included.
4. Determine what each file appears to contain.
5. Don't modify or clean anything yet.

## Task 2 — Programmatic Data Inspection
Task 1 Complete
Task 2 Active

1. Management's objective
We manually reviewed the CSV. Now I want you to use Python and Pandas to verify what we observed.

Our goal is to understand the dataset's structure and identify issues that might not be obvious when looking through individual rows.

2. Your assignments
We'll break this into smaller steps.
Step	Assignment
2.1	Import the dataset into Pandas
2.2	Inspect the dataset dimensions
2.3	Review column names and data types
2.4	Check for missing values
2.5	Check for duplicate records
2.6	Investigate inconsistent values

3. First assignment: Load the dataset
Your first job is to get the CSV into a Pandas DataFrame.

The file is located here:
data/job_market_data.csv


I want you to write the code yourself.

Manager's hint: Think back to your Pandas lessons. What function do we use to read a CSV file into a DataFrame?

Don't worry about the other steps yet.

4. What I expect from you
Once you've loaded the dataset, tell me:
- Did it load successfully?
- What variable did you assign the DataFrame to?
- Did you encounter any errors?

Next assignment: Duplicate investigation
I want you to investigate whether we have duplicate records.

Think about which Pandas method would help you:
1. Identify duplicate rows.
2. Count how many duplicates exist.
Don't change or remove anything yet.

Manager's question: What method would you use to check for duplicate records? thats a no. everything comes back false and count is 0

Next assignment: Validate individual columns
I want you to investigate the unique values in these columns:
1. location
2. work_type
3. experience
Your objective: Look for inconsistent spelling, unexpected values, or information appearing in the wrong column.

Manager's question:

Which Pandas method would you use to see all the unique values in a column? would use the .unique
prints out this 
['New York, NY' 'Baltimore, MD' 'Remote' 'Washington, DC'
 'Philadelphia, PA'] location
['Remote' 'On-site' 'Hybrid'] worktype 
['1-3 years' 'Entry' '3-5 years'] experience

Next assignment — Investigate the affected records
I want you to determine:

How many records have Remote in the location column? 41 records

Then we'll examine those records together.

Don't modify anything yet.

You're doing well. Notice how we're using each inspection step to develop better questions rather than jumping straight into cleaning.

Next assignment: Investigate those 41 records
I want you to look at the relationship between location and work_type.

Specifically, determine how many of those 41 records have:
- work_type = Remote
- work_type = Hybrid
- work_type = On-site
Why?

Before approving a cleaning strategy, management needs to know whether the misplaced location value is consistent or whether it affects different work arrangements.