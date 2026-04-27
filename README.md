# ✈️ Airline Performance Analytics System

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Data-Pandas-orange)
![MySQL](https://img.shields.io/badge/Database-MySQL-blue)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-green)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 Overview

It is an **end-to-end airline operations analytics system** designed to analyze flight data and generate **actionable operational insights**.

This project simulates a real-world analytics pipeline used by aviation companies to:

* Monitor flight performance ✈️
* Analyze delays and operational efficiency ⏱️
* Evaluate aircraft utilization 🛫
* Track load factor and capacity usage 📊
* Identify high-performing and problematic routes 📍

---

## 🎯 Key Objectives
* Perform end-to-end analysis on airline operations data
* Analyze flight delays and categorize performance
* Evaluate load factor across aircraft types
* Identify top revenue-generating routes
* Understand delay patterns and operational inefficiencies
* Generate actionable business insights

---

## 🏗️ Project Architecture

```text
Data → Preprocessing → Feature Engineering → EDA → Visualization → Database → Insights
```

---

### 📂 Project Structure

```text
airline-performance-analytics/
│
├── data/
│   └── Airline_Operations_Revenue_Intelligence.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── eda.py
│   ├── visualization.py
│   ├── database.py
│   └── insights.py
│
├── aeropulse_operations_dashboard.png 
│
├── main.py
├── requirements.txt
├── README.md
├── .env (ignored)
└── .gitignore
```

## ⚙️ Features

✔️ Data Cleaning & Preprocessing (missing values, duplicates, outliers)

✔️ Feature Engineering
→ Route Creation, Load Factor, Delay Categories, Day Type

✔️ Delay Analysis
→ On-Time | Minor Delay | Major Delay

✔️ Exploratory Data Analysis (EDA)

✔️ Advanced Visualization Dashboard

✔️ MySQL Database Integration (via SQLAlchemy)

✔️ Secure Configuration using `.env`

✔️ Business Insights Generation

---

## 📊 Dashboard
![Airline Performance Dashboard](aeropulse_operations_dashboard.png)


### 🔍 Key Observations:
* 📌 Certain routes consistently experience higher delays
* 📌 Load factor varies significantly across aircraft types
* 📌 A small number of routes generate the majority of revenue
* 📌 Most flights fall under on-time or minor delay categories
* 📌 Higher delays may impact load factor and efficiency

---

## 🛠️ Tech Stack

| Category       | Tools Used    |
| -------------- | ------------- |
| Language       | Python        |
| Data Analysis  | Pandas        |
| Visualization  | Matplotlib    |
| Database       | MySQL         |
| ORM            | SQLAlchemy    |
| Env Management | python-dotenv |

---

## 🔐 Environment Setup

Create a `.env` file in the root directory:

```env
DB_CONNECTION=mysql+mysqlconnector://username:password@localhost/dataanalysisproject
```

> ⚠️ This file is excluded using `.gitignore` for security.

---

## ▶️ How to Run

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/airline-performance-analytics.git
cd airline-performance-analytics
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```
---

### 3️⃣ Add Dataset

Place your dataset inside:

```text
data/Airline_Operations_Revenue_Intelligence.csv
```

---

### 4️⃣ Configure Environment

Create `.env` file and add your database credentials

---

### 5️⃣ Run Project

```bash
python main.py
```
---

## 📈 Output

* 📊 Airline Operations Dashboard
* 📉 Delay & Load Factor Analysis
* 📍 Route Performance Insights
* 🗄️ Data stored in MySQL (optional)

---

## 🔍 Key Business Insights

*High-delay routes can be targeted for operational improvements
*Aircraft with lower load factors indicate inefficient capacity usage
* Revenue is concentrated among a few key routes
* Delay categorization helps identify service reliability issues
* Operational efficiency can be improved through route-level analysis

---

## 📬 Connect With Me

<p align="center">
  <a href="https://www.linkedin.com/in/kakarla-prem-chandu-0555a832a//" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Visit%20Profile-blue?style=for-the-badge&logo=linkedin" />
  </a>
</p>

---
