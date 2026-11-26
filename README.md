# 📊 Sales ETL Pipeline & Analytics Dashboard

<p align="center">
  <b>An End-to-End Data Engineering Project for Sales Data Processing, Transformation, SQL Analytics, and Interactive Visualization.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly" />
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest" />
</p>

---

## 🚀 Project Overview

The **Sales ETL Pipeline** is an end-to-end data engineering project that automates the process of extracting, cleaning, transforming, and loading sales data into an SQLite database.

The project uses Python and Pandas for data processing, SQL for business analysis, and Streamlit with Plotly to build an interactive sales analytics dashboard.

It transforms raw sales data into structured, meaningful insights that help understand revenue trends, product performance, customer activity, and payment preferences.

## 🎯 Project Objectives

- Build an automated ETL workflow.
- Extract sales data from multiple CSV files.
- Clean and validate inconsistent datasets.
- Identify duplicate and invalid records.
- Store cleaned data in an SQLite database.
- Perform business analysis using SQL queries.
- Visualize sales performance through an interactive dashboard.
- Implement automated testing and execution logging.

## 🏗️ Project Architecture

```text
       RAW CSV DATA
             |
             v
     +---------------+
     |    EXTRACT    |
     | Python/Pandas |
     +---------------+
             |
             v
     +---------------+
     |   TRANSFORM   |
     | Data Cleaning |
     | Validation    |
     | Duplicate Removal
     +---------------+
             |
       +-----+------+
       |            |
       v            v
  CLEAN DATA   REJECTED DATA
       |
       v
     +---------------+
     |