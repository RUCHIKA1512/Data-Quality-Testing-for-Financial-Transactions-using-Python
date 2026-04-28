# Data-Quality-Testing-for-Financial-Transactions-using-Python
A Python-based QA project where I performed data validation on a financial transactions dataset. I implemented automated checks for missing values, duplicates, and invalid transaction data, and identified real data inconsistencies.

I used a dataset from Kaggle:
https://www.kaggle.com/datasets/rupakroy/online-payments-fraud-detection-dataset

---

## What I did in this project
I created a Python script to test the dataset using different validation checks.  
Instead of manually checking data, I automated the process.

---

## Test Cases I Covered

- Checked if there are any missing values  
- Checked for duplicate records  
- Verified that transaction amounts are greater than 0  
- Validated that fraud column contains only 0 and 1  
- Checked that transaction type is not empty  

---

## Results

- No missing values found  
- No duplicate records found  
- Fraud column values are correct  
- Transaction type column is clean  
- Found **16 invalid transaction records** where amount was less than or equal to 0  

I also printed a few invalid records to understand the issue better.

---

## Tools Used

- Python  
- Pandas  
- VS Code  

---

## What I learned

- How QA testing works on real datasets  
- How to write validation checks in Python  
- How to identify and analyze incorrect data  
- Importance of data quality in financial systems  

---

## Project Structure

QA-Data-Testing/
│── data.csv  
│── qa_test.py  
│── README.md  
│── test_cases.txt  

---

made by-
Ruchika Srivastava  
