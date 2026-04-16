# 🚀 Sales Analytics Dashboard (Automated ETL Pipeline)

## 📌 Overview

This project is an end-to-end **Sales Analytics Automation System** that fetches data from a REST API, processes it using Python, stores it in MySQL, and generates automated Excel dashboards with visual insights.

The system is fully automated using a scheduler, eliminating manual reporting efforts.

---

## 🧩 Architecture

API → Python (Pandas) → Data Validation → MySQL → Excel Dashboard → Scheduler

---

## ⚙️ Tech Stack

- **Python** (Pandas, Requests, PyMySQL, OpenPyXL, Schedule)
- **MySQL** (Database & storage)
- **Excel Automation** (Dashboard & Charts)
- **REST API** (Data source)

---

## 🔥 Features

- ✅ API Data Ingestion (Real-time data fetching)
- ✅ Data Transformation using Pandas
- ✅ Data Validation (nulls, duplicates, invalid values)
- ✅ MySQL Database Integration
- ✅ Automated Excel Dashboard Generation
- ✅ Charts for Category-wise Analysis
- ✅ Scheduled Automation (Daily execution)
- ✅ End-to-End ETL Pipeline

---

## 📊 Dashboard Preview

(Add screenshot here)

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/sales-analytics-dashboard.git
cd sales-analytics-dashboard
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup MySQL

- Create database: `sales_db`
- Update credentials in scripts

### 4. Run Pipeline

```bash
python scripts/load_data.py
```

### 5. Generate Dashboard

```bash
python scripts/export_to_excel.py
```

### 6. Run Automation

```bash
python scripts/scheduler.py
```

---

## 📈 Output

- MySQL database populated with sales data
- Excel dashboard with:
  - Category-wise sales chart
  - Top products analysis

---

## 🧠 Key Learnings

- Built real-world ETL pipeline
- Handled database authentication issues
- Automated reporting workflows
- Integrated multiple technologies

---

## 🚀 Future Improvements

- Add Power BI dashboard
- Deploy pipeline on cloud
- Add advanced analytics

---

## 👨‍💻 Author

**Arnav Priyadarshi**
B.Tech Computer Engineering

---
