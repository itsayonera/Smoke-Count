# 🚭 SmokeLess

> A simple and intuitive smoking habit tracker built with **Python** and **Streamlit** to help users understand their smoking habits, spending, and progress through insightful analytics.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Overview

SmokeLess is a personal habit-tracking application that records every cigarette smoked, calculates spending, and visualizes smoking trends over time.

Instead of only counting cigarettes, the application helps users gain awareness of their smoking patterns by presenting meaningful statistics and interactive charts.

---

## ✨ Features

### 🚬 Smoking Tracker
- Log every cigarette
- Record timestamp automatically
- Record cigarette brand
- Record custom price for each cigarette

### 📊 Dashboard
- Today's cigarette count
- Today's spending
- Total cigarettes smoked
- Total money spent

### 📈 Analytics
- Daily smoking trend
- Monthly cigarette statistics
- Monthly spending
- Weekly smoking pattern
- Brand statistics

### 📜 History
- View recent smoking history
- Date & time for every entry
- Delete incorrect entries *(coming soon)*

### 💰 Spending Analysis
- Supports different prices for different cigarette brands
- Automatically calculates total expenditure

---

## 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- JSON

---

## 📂 Project Structure

```
SmokeLess/
│
├── app.py
├── tracker.py
├── analytics.py
├── storage.py
├── utils.py
│
├── data/
│   └── smoking_data.json
│
├── assets/
├── screenshots/
│
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

Clone the repository.

```bash
git clone https://github.com/yourusername/SmokeLess.git
```

Navigate into the project.

```bash
cd SmokeLess
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
streamlit run app.py
```

---

## 📷 Screenshots

### Dashboard

> *(Add screenshot here)*

```
screenshots/dashboard.png
```

### Analytics

> *(Add screenshot here)*

```
screenshots/analytics.png
```

### History

> *(Add screenshot here)*

```
screenshots/history.png
```

---

## 📅 Planned Features

- Delete history entries
- Edit existing entries
- Sidebar navigation
- Settings page
- Favorite brands
- Daily smoking goal
- Savings calculator
- Calendar heatmap
- CSV / Excel export
- PDF report generation

---

## 💡 Why I Built This

Smoking is often measured by the number of cigarettes smoked, but the financial impact and long-term habits are rarely visualized.

SmokeLess was built to provide a simple, data-driven way to monitor smoking behavior and spending through an easy-to-use dashboard.

This project also demonstrates modular software architecture, local data persistence, and interactive data visualization using Python.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Touhidul Islam Ayon**

Computer Science & Engineering Graduate

AI • Cybersecurity • Software Development

GitHub: https://github.com/yourusername

LinkedIn: https://linkedin.com/in/itsayonera
