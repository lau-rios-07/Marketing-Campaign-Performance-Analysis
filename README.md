# Marketing Campaign Performance Analysis

Business-focused marketing campaign analysis using Python, SQL, and Power BI to identify the customer characteristics and behavioral patterns associated with campaign response and provide data-driven recommendations to improve marketing targeting effectiveness.

---

## Author

Lautaro Rios

Data Analytics Portfolio Project

---

# Executive Summary

Marketing campaigns often generate uneven results because customer engagement is influenced by demographic characteristics, purchasing behavior, customer value, and previous interactions with the company.

This project analyzes customer response behavior using the Marketing Campaign dataset and follows a hypothesis-driven approach to identify the factors most strongly associated with successful campaign engagement.

The analysis combines data cleaning, exploratory analysis, SQL validation, hypothesis testing, and interactive dashboard development to investigate the relationship between campaign response and variables such as income, spending behavior, recency, digital purchases, customer demographics, and historical campaign acceptance.

The results reveal that campaign responders tend to be higher-income customers, spend significantly more, purchase more recently, engage more through digital channels, and have a stronger history of accepting previous marketing campaigns.

The final deliverable includes a four-page Power BI dashboard designed to support marketing decision-making through customer segmentation, behavioral analysis, and actionable business recommendations.

---

# Dataset

**Dataset:** Customer Personality Analysis

**Source:** Kaggle

**Link:** https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis

### Dataset Overview

* 2,236 customer records
* Customer demographic attributes
* Purchase behavior variables
* Campaign response indicators
* Historical marketing campaign acceptance data

### Key Variables

* Income
* Education
* Marital Status
* Dependents
* Total Spending
* Recency
* Web Purchases
* Catalog Purchases
* Store Purchases
* Previous Campaign Acceptance
* Campaign Response

---

# Business Objective

Identify the demographic and behavioral characteristics associated with campaign response in order to improve customer targeting, increase conversion rates, and optimize marketing investment.

---

# Methodology

The project was developed following a structured analytics workflow.

### 1. Data Cleaning

Raw data was cleaned using Python and Pandas.

Main cleaning steps included:

* Handling missing values
* Standardizing categorical variables
* Creating derived metrics
* Validating data consistency
* Exporting analysis-ready datasets

Cleaning logic is documented in:

```text
Python/01_data_cleaning.py
```

---

### 2. Exploratory Data Analysis (EDA)

Customer behavior and campaign response patterns were explored across multiple business dimensions:

* Customer Income
* Historical Spending
* Customer Recency
* Education Level
* Marital Status
* Dependents
* Digital Purchases
* Previous Campaign Acceptance

---

### 3. Business Hypothesis Testing

Business hypotheses were formulated and validated using SQL queries and statistical comparison.

Validated hypotheses included:

* Higher-income customers are more likely to respond.
* High-spending customers are more likely to respond.
* Recently active customers are more likely to respond.
* Customers with fewer dependents are more likely to respond.
* Customers with stronger digital purchasing behavior are more likely to respond.
* Customers who accepted previous campaigns are significantly more likely to respond again.

Validation logic is documented in:

```text
SQL/sql_validation_queries.sql
Reports/hypothesis_validation.md
```

---

# Key Findings

### Income

Campaign responders exhibit substantially higher income levels.

* Responders: $60,161
* Non-Responders: $50,839

Higher-income customers demonstrate stronger campaign engagement.

---

### Historical Spending

Responders generate significantly higher customer value.

* Responders: $988
* Non-Responders: $539

High-value customers are considerably more receptive to marketing campaigns.

---

### Recency

Customers who purchased more recently respond more frequently.

* Responders: 35 days
* Non-Responders: 51 days

Recent activity is strongly associated with campaign engagement.

---

### Digital Purchasing Behavior

Digital buyers consistently demonstrate higher response rates.

* Responders: 9.27 digital purchases
* Non-Responders: 6.30 digital purchases

Digital channels represent a valuable indicator of customer responsiveness.

---

### Previous Campaign Acceptance

Previous campaign engagement emerged as the strongest predictor of future response.

Examples:

* Campaign 1: 23.5% vs 3.4%
* Campaign 3: 23.2% vs 4.5%
* Campaign 5: 27.4% vs 4.7%

Customers who previously accepted campaigns are substantially more likely to engage again.

---

### Education

Response rates increase with educational attainment.

| Education  | Response Rate |
| ---------- | ------------- |
| PhD        | 20.66%        |
| Master     | 15.45%        |
| Graduation | 13.41%        |
| 2nd Cycle  | 10.84%        |
| Basic      | 3.70%         |

---

### Marital Status

Campaign response varies considerably across marital groups.

| Marital Status | Response Rate |
| -------------- | ------------- |
| Widow          | 24.68%        |
| Single         | 22.15%        |
| Divorced       | 20.69%        |
| Married        | 11.35%        |
| Together       | 10.34%        |

Single, divorced, and widowed customers represent the most responsive demographic segments.

---

# Dashboard Preview

## Page 1 — Executive Overview

![Executive Overview](Images/marketing_page1_overview.png)

Provides a high-level overview of campaign performance, customer response distribution, customer value, and engagement indicators.

---

## Page 2 — Customer Profile

![Customer Profile](Images/marketing_page2_customer_profile.png)

Identifies the demographic characteristics associated with higher campaign response rates.

---

## Page 3 — Behavioral Drivers

![Behavioral Drivers](Images/marketing_page3_behavioral_drivers.png)

Analyzes customer purchasing behavior, digital engagement patterns, and historical campaign acceptance.

---

## Page 4 — Strategic Summary

![Strategic Summary](Images/marketing_page4_conclusion.png)

Summarizes the most important findings, highest-probability responder profile, business recommendations, and executive conclusions.

---

# Highest Probability Responder Profile

The analysis identifies the following customer profile as the most likely to respond to future campaigns:

* High income
* High historical spending
* Recently active customer
* Strong digital purchasing behavior
* Previous campaign acceptance history
* Higher education level
* Single, divorced, or widowed
* Few or no dependents

---

# Business Recommendations

### Prioritize Previous Responders

Campaign acceptance history should be incorporated into customer targeting strategies.

### Focus on High-Value Customers

Allocate marketing investment toward customers with higher spending and income levels.

### Strengthen Digital Marketing

Customers who actively purchase through digital channels exhibit stronger campaign responsiveness.

### Build Predictive Targeting Models

Combine demographic and behavioral indicators to improve campaign efficiency.

### Re-Engage Recently Active Customers

Launch campaigns shortly after purchases to maximize engagement probability.

---

# Tech Stack

| Category | Tools |
|-----------|---------|
| Data Cleaning | Python, Pandas |
| Data Analysis | SQL, SQLite |
| Data Visualization | Power BI |
| Documentation | Markdown |
| Development Environment | VS Code |

---

# Skills Demonstrated

- Data Cleaning
- Exploratory Data Analysis (EDA)
- SQL Query Development
- Hypothesis Testing
- Business Analytics
- Customer Segmentation
- Dashboard Design
- Data Storytelling
- Marketing Analytics
- Business Recommendations

---

# Project Structure

```text
Marketing-Campaign-Performance-Analysis/
│
├── README.md
│
├── Dashboard/
│   └── dashboard_marketing_campaign.pbix
│
├── Reports/
│   ├── executive_report.md
│   └── hypothesis_validation.md
│
├── SQL/
│   └── sql_validation_queries.sql
│
├── Python/
│   └── 01_data_cleaning.py
│
└── Images/
    ├── marketing_page1_overview.png
    ├── marketing_page2_customer_profile.png
    ├── marketing_page3_behavioral_drivers.png
    └── marketing_page4_conclusion.png
```

---

This project demonstrates an end-to-end business analytics workflow, combining data cleaning, SQL validation, exploratory analysis, hypothesis testing, and dashboard development to identify the customer segments most likely to engage with marketing campaigns and support data-driven marketing decisions.
