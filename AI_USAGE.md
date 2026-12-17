# AI Usage

## General Statement

I used ChatGPT (GPT-6.2) and Claude throughout this lab to help me understand programming concepts, provide foundational code, explain individual commands, troubleshoot errors, and assist with documentation. AI also helped me understand how relational databases work and how SQL and Python can be used together. I reviewed the generated code, worked through its functionality, and verified the results before incorporating them into my project. 

## Example 1: SQL Query Development

**AI Tool:** ChatGPT (GPT-6.2)

**Prompt:**

Explain what Query 1 is asking me to accomplish, and then guide me through developing the SQL query needed to count protein-altering mutations for each patient across the five selected genes. Explain how the database tables are connected and what each part of the query does so that I can understand and verify the results.

**AI Response:**

ChatGPT explained how table relationships, joins, filtering, grouping, and counting could be used to construct the query. It provided foundational SQL base code and explained how to retain patients without qualifying mutations while excluding Silent mutations. I incorporated the code into `queries.sql` after working through its functionality. I verified that Query 1 returned the expected 2,830 rows and a total of 746 qualifying mutations. I manually checked the first patient, TCGA-05-4244, against the original database and confirmed that the patient had one qualifying KRAS mutation and zero qualifying mutations in the other four selected genes. This matched the results of my SQL query. 

## Example 2: Independent Feature Table Verification

**AI Tool:** Claude

**Prompt:**

Using only the original SQLite database and the Lab 4 instructions, independently construct the required feature table. Once completed, compare the independently generated table against my final feature table. Perform a cell by cell comparison using patient IDs and column names to determine whether the data values, missing values, and mutation counts match.  

**AI Response:**

Claude independently generated a feature table without access to my existing SQL code, Python script, or results. After I provided my completed feature table, Claude reported performing a cell by cell comparison using pandas. Both tables contained 566 rows and 11 columns. All 566 patient identifiers and 5,660 non-identifier data values matched, with no duplicate patient IDs or mismatched values. The missing clinical values and individual gene mutation counts also matched. The only reported difference was numerical formatting, such as representing age as 70 instead of 70.0. 

I used this independent comparison as an additional method of verifying the accuracy of my final feature table and the results of my SQL and Python code. I compared Claude's reported findings with my previous verification checks, including patient counts, missing clinical values, and mutation counts. The matching results increased my confidence that the tables were joined and reshaped correctly and that no patient information was lost. As a result, no changes to my final feature table were necessary. 