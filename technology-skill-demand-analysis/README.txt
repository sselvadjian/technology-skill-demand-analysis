Technology skill demand analysis

IBM Data Analyst Capstone Project



📌 Project Overview

This project analyzes current and future in-demand technology skills by combining multiple data sources, including the Stack Overflow Developer Survey, job postings data accessed via APIs, and web-scraped programming language salary data.

The goal is to identify trends in programming languages, databases, cloud platforms, and tools, and to translate these insights into actionable recommendations for organizations and professionals.


The project follows an end-to-end data analytics workflow:

data collection → data wrangling → analysis → visualization → storytelling.



🎯 Objectives

Identify the most in-demand programming languages

Analyze demand for database technologies

Compare developer-reported usage with employer demand

Explore current vs future technology trends

Present insights through dashboards and an executive-ready report



📂 Data Sources

Stack Overflow Developer Survey
Developer-reported data on languages, databases, platforms, roles, and demographics.

Job Postings API (Jobs_API)
Real-world employer demand for skills retrieved via REST API.

Programming Languages Web Page (HTML)
Salary-related data collected via web scraping.

Note: Raw datasets exceeding GitHub’s file size limits are not included.
Cleaned and aggregated data used for analysis is provided.



🧰 Tools & Technologies

Python – Data parsing, wrangling, and exploratory data analysis (EDA)

Pandas – Data manipulation and aggregation

SQL – Data querying, filtering, and validation

Microsoft Excel – Aggregation and business-friendly reporting

Google Looker Studio – Interactive dashboards and visualizations

Microsoft PowerPoint – Executive presentation and storytelling



🔄 Methodology

 + Data Collection

	Imported survey data from CSV and Excel files

	Retrieved job posting data using REST APIs

	Scraped structured data from an HTML web page

 + Data Wrangling

	Cleaned and standardized categorical fields

	Processed multi-value columns (delimiter-separated values)

	Handled missing and inconsistent data

	Applied SQL and Pandas for aggregation and validation

 + Analysis & Visualization

	Aggregated demand metrics across datasets

	Compared current usage vs future trends

	Built dashboards and bar charts ordered by demand

	Showed results in PowerPoint for reporting



 + ## Useful Scripts

	Cleaning multi-value text columns:
	Some survey fields contained multiple values in a single cell (e.g. `"Python; SQL; JavaScript"`).
	To normalize and analyze these fields, I used the following approach:

	`scripts/split_explode_count.py`

	This method splits, explodes, trims, and aggregates values into a clean frequency table.




📈 Key Findings

JavaScript, Python, SQL, and HTML/CSS form the foundation of most development and data roles.

Python is emerging as the most strategic future skill, driven by data and automation use cases.

Relational databases, particularly PostgreSQL, remain critical despite the growth of NoSQL.

Cloud adoption is mature and concentrated, with AWS, Google Cloud, and Microsoft Azure dominating.

Employer demand and developer experience show strong alignment, validating market relevance.



💡 Implications

Organizations should prioritize foundational, versatile skills when hiring and upskilling.

Training programs should focus on cloud-native and data-centric capabilities.

Developers should invest in adaptable skill sets combining programming, databases, and cloud platforms.

Continuous labor market analysis improves future skill forecasting.



📊 Deliverables

✔️ Cleaned and aggregated datasets

✔️ Excel report (job-postings.xlsx)

✔️ Data visualizations and dashboards (Looker Studio)

✔️ Final project report (PowerPoint)






Sevan Selvadjian
Data Analyst

IBM Data Analyst Capstone Project