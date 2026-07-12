# 🎬 Netflix Data Analysis Dashboard

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?style=for-the-badge&logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-4C72B0?style=for-the-badge)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter)

</p>

---

# 📖 Project Overview

**Netflix Data Analysis Dashboard** is a Python-based desktop application that combines **Exploratory Data Analysis (EDA)** with an interactive **Graphical User Interface (GUI)** to analyze a Netflix Movies and TV Shows dataset.

The project demonstrates the complete workflow of a data analysis application—from user authentication to interactive visualization. Users can securely register and log in before accessing a dashboard containing multiple analytical visualizations. Each visualization is accompanied by concise insights, enabling users to understand trends and patterns within the dataset.

This project was developed as part of my **Python for Data Science Summer Training**, with the objective of applying data analysis techniques, visualization, GUI development, and database integration in a single real-world project.

---

# 🎯 Objectives

- Perform Exploratory Data Analysis (EDA) on a Netflix dataset.
- Extract meaningful insights through statistical visualization.
- Develop an interactive dashboard using Tkinter.
- Implement user authentication using SQLite.
- Integrate multiple Python libraries into a complete desktop application.

---

# 📑 Table of Contents

- Project Overview
- Objectives
- Features
- Technologies Used
- Dataset Information
- Project Structure
- Analysis Performed
- Major Findings
- Application Workflow
- Installation
- How to Run
- Screenshots
- Future Enhancements
- Author
- Acknowledgements

---

# ✨ Features

### 🔐 Authentication System

- User Registration
- User Login
- SQLite Database Integration
- Username Validation
- Secure Authentication Workflow

---

### 📊 Data Analysis

- Exploratory Data Analysis (EDA)
- Statistical Visualizations
- Trend Analysis
- Correlation Analysis
- Genre Analysis
- Ratings Analysis
- Popularity Analysis

---

### 🖥️ Interactive Dashboard

- Tkinter-based GUI
- Netflix-inspired Interface
- Interactive Navigation Buttons
- Dynamic Image Display
- Graph-wise Insights

---

### 📈 Visualization

- Bar Charts
- Line Charts
- Histogram
- Scatter Plot
- Correlation Heatmap
- Pie Chart

---

# 🛠️ Technologies Used

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| GUI Development | Tkinter |
| Database | SQLite3 |
| Image Processing | Pillow (PIL) |
| Development Environment | Jupyter Notebook, VS Code |

---

# 📂 Dataset Information

| Attribute | Details |
|----------|---------|
| Dataset | Netflix Movies & TV Shows |
| Source | Kaggle |
| Format | CSV |
| Purpose | Exploratory Data Analysis & Visualization |

---

# 📁 Project Structure

```text
Netflix Data Analysis Dashboard/
│
├── images/
│   ├── netflix_logo.png
│   ├── Top 10 Languages.png
│   ├── Top 10 Most popular shows.png
│   ├── Top 10 Most Voted shows.png
│   ├── Ratings distribution.png
│   ├── Releases per year.png
│   ├── Average Popularity per Year.png
│   ├── Popularity vs rating.png
│   ├── Correlation Analysis.png
|   ├── Genre Analysis.png
│
├── screenshots/
│   ├── Login_window.png
│   ├── Registration_window.png
│   ├── Netflix_GUI_Dashboard.png
│   ├── Top 10 languages.png
│   ├── Top 10 Most popular shows.png
│   ├── Rating distributions.png
│   ├── Popularity vs Ratings.png
│   ├── Genre Analysis.png
│   └── Correlation Analysis.png
│
├── login.py
├── registration.py
├── database.py
├── mymoviedb.csv
├── Netflix_Data_Analysis.ipynb
├── README.md
└── .gitignore
```

---

> **Note:** The `users.db` file is intentionally excluded from the repository because it contains locally generated user credentials. Running `database.py` will automatically create a fresh database.
---

# 📊 Analysis Performed

The dashboard provides nine interactive analytical modules, each designed to answer a specific business or data-driven question about the Netflix dataset.

| Analysis | Objective |
|----------|-----------|
|  Top 10 Languages | Identify the most frequently occurring languages represented in the dataset. |
|  Top 10 Most Popular Shows | Discover the titles with the highest popularity scores based on audience interest. |
|  Top 10 Most Voted Shows | Analyze the titles that have received the greatest number of audience votes. |
|  Ratings Distribution | Examine how user ratings are distributed across all titles. |
|  Content Releases per Year | Study the trend of content production over time. |
|  Average Popularity per Year | Evaluate how average popularity has changed across different release years. |
|  Popularity vs Ratings | Investigate whether audience ratings influence a title's popularity. |
|  Genre Analysis | Explore the most dominant genres available in the dataset. |
|  Correlation Analysis | Measure relationships among popularity, ratings, and vote counts. |

---

# 📈 Major Findings

The exploratory data analysis revealed several noteworthy patterns within the Netflix dataset:

- **Language Diversity:** English accounts for the largest share of content in the dataset, while Japanese, Spanish, French, Korean, and Chinese collectively reflect Netflix's expanding multilingual catalog and global audience.

- **Audience Preferences:** Recent blockbuster titles, including *Spider-Man: No Way Home*, *The Batman*, and *No Exit*, recorded the highest popularity scores, demonstrating strong viewer engagement with newly released content.

- **Viewer Engagement:** Titles with the highest vote counts are primarily internationally recognized films, suggesting that established and critically acclaimed productions continue to attract sustained audience participation.

- **Rating Trends:** The majority of titles fall within the **6–8 rating range**, indicating that most content receives moderate to favorable audience reception.

- **Content Growth:** Annual content releases show a consistent upward trend leading up to approximately **2020**, followed by a gradual stabilization, reflecting Netflix's rapid expansion during that period.

- **Popularity Evolution:** Average popularity is noticeably higher for more recent releases, suggesting increasing audience interaction with newly available titles.

- **Genre Distribution:** Drama and Comedy emerge as the most prevalent genres within the dataset, emphasizing Netflix's focus on delivering content that appeals to a broad and diverse audience.

- **Relationship Between Popularity and Ratings:** Although a positive relationship exists between popularity and ratings, the correlation is relatively weak, indicating that audience interest is influenced by multiple factors beyond ratings alone.

- **Correlation Analysis:** Popularity, vote count, and ratings exhibit only weak positive correlations with one another, highlighting that these metrics measure different aspects of audience behavior rather than being directly dependent.

---

# 🔄 Application Workflow

The application follows a structured workflow that guides users from authentication to interactive data exploration.

```text
                    User Starts Application
                              │
                              ▼
                    User Registration (New User)
                              │
                              ▼
                     User Login Authentication
                              │
                              ▼
                  SQLite Database Verification
                              │
                              ▼
               Netflix Data Analysis Dashboard
                              │
                              ▼
        User Selects an Analysis from the Sidebar
                              │
                              ▼
        Selected Graph is Displayed on the Dashboard
                              │
                              ▼
            User Interprets the Visualization &
                   Corresponding Key Insights
```

---

# 🚀 Installation

## Clone the repository

```bash
git clone https://github.com/ShatakshiSri20/Netflix-Data-Analysis-Dashboard.git
```

---

## Navigate to the project directory

```bash
cd Netflix-Data-Analysis-Dashboard
```

---

## Install the required libraries

```bash
pip install -r requirements.txt
```

---


# ▶️ How to Run the Project

### Step 1: Create the Database

Run the following command to create the SQLite database (`users.db`) required for user authentication.

```bash
python database.py
```

---

### Step 2: Register a New User

Launch the registration window and create a new account.

```bash
python registration.py
```

---

### Step 3: Log In

Launch the login window.

```bash
python login.py
```

---

### Step 4: Access the Dashboard

Sign in using your registered username and password. After successful authentication, the **Netflix Data Analysis Dashboard** will open automatically.

---

### Step 5: Explore the Analyses

Use the dashboard's navigation buttons to explore the following analyses:

-  Average Popularity per Year
-  Top 10 Most Popular Shows
-  Top 10 Most Voted Shows
-  Top 10 Languages
-  Ratings Distribution
-  Popularity vs Ratings
-  Genre Analysis
-  Correlation Analysis
-  Content Releases per Year

Each analysis displays an interactive visualization along with professionally summarized insights and key conclusions.
---

# 📸 Application Screenshots

The following screenshots provide an overview of the application's interface and some of the analytical visualizations available within the dashboard.

---

## 🔐 Authentication

### Login Window

![Login Window](screenshots/Login_window.png)

The login interface authenticates registered users before granting access to the dashboard.

---

### Registration Window

![Registration Window](screenshots/Registration_window.png)

New users can create an account, which is securely stored in the SQLite database.

---

## 🖥️ Dashboard

### Netflix Data Analysis Dashboard

![Dashboard](screenshots/Netflix_GUI_Dashboard.png)

The dashboard serves as the central interface, allowing users to navigate through different analyses using interactive buttons.

---

## 📊 Sample Visualizations

### 🌍 Top 10 Languages

![Top Languages](screenshots/Top%2010%20languages.png)

---

### ⭐ Top 10 Most Popular Shows

![Top Popular Shows](screenshots/Top%2010%20Most%20popular%20shows.png)

---

### 📊 Ratings Distribution

![Ratings Distribution](screenshots/Rating%20distributions.png)

---

### 📈 Popularity vs Ratings

![Popularity vs Ratings](screenshots/Popularity%20vs%20Ratings.png)

---

### 🎭 Genre Analysis

![Genre Analysis](screenshots/Genre%20Analysis.png)

---

### 🔗 Correlation Analysis

![Correlation Analysis](screenshots/Correlation%20Analysis.png)

---

# 💡 Skills Demonstrated

This project demonstrates practical experience in:

- Python Programming
- Exploratory Data Analysis (EDA)
- Data Cleaning & Preprocessing
- Statistical Data Visualization
- GUI Development using Tkinter
- SQLite Database Integration
- File Handling
- Python Package Integration
- Object-Oriented Programming Concepts
- Project Documentation
- Git & GitHub

---

#  Future Enhancements

The project can be further enhanced by implementing the following features:

-  Encrypt user passwords using secure hashing algorithms.
-  Add advanced search and filtering capabilities for dashboard analyses.
-  Export graphs and analytical reports to PDF or Excel.
-  Integrate live datasets using external APIs.
-  Introduce additional statistical and predictive analyses.
-  Improve the user interface with a modern responsive design.
-  Upgrade from SQLite to MySQL or PostgreSQL for larger-scale deployments.
-  Develop a web-based version using Flask or Django.

---

#  Acknowledgements

- Kaggle for providing the Netflix Movies & TV Shows dataset.
- Python open-source community for the excellent libraries used in this project.


---

# 👩‍💻 Author

## Shatakshi Srivastava

**B.Tech Student | Artificial Intelligence & Machine Learning**

### GitHub

https://github.com/ShatakshiSri20

---

# ⭐ Support

If you found this project helpful or interesting, consider giving this repository a **Star ⭐** on GitHub.

Your support is greatly appreciated.
