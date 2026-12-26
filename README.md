# Auspify Technologies - Data Analysis Using Python Internship

![Python](https://img.shields.io/badge/Python-3.12.10-blue)
![Domain](https://img.shields.io/badge/Domain-Data%20Analysis-orange)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)
![Progress](https://img.shields.io/badge/Tasks%20Completed-2%2F6-green)

## Overview

I use Python to explore the Netflix catalog supplied by Auspify Technologies. The project covers data cleaning, content distribution, country and release-year trends, ratings, genres and business reporting.

## Internship Details

| Particular | Details |
|---|---|
| Intern | Priyanshu Mohanty |
| Organization | Auspify Technologies |
| Domain | Data Analysis Using Python |
| Start Date | 22 December 2026 |
| End Date | 22 January 2027 |
| Work Mode | Remote |
| Total Tasks | 6 |
| Minimum Required Tasks | 4 |
| Personal Target | 6 |
| Current Status | In Progress |

## Task Progress

**2/6 tasks completed (33.33%)**

| Task | Task Name | Difficulty | Status |
|---|---|---|---|
| 01 | [Netflix Data Cleaning & Preparation](./Task-1-Data-Cleaning/) | Easy | ✅ Completed |
| 02 | [Content Type Analysis Dashboard](./Task-2-Content-Type-Analysis/) | Easy | ✅ Completed |
| 03 | [Country-Wise Netflix Content Analysis](./Task-3-Country-Wise-Analysis/) | Medium | ⏳ Pending |
| 04 | [Trend Analysis by Release Year](./Task-4-Release-Year-Analysis/) | Medium | ⏳ Pending |
| 05 | [Content Rating & Genre Analysis](./Task-5-Rating-Genre-Analysis/) | Advanced | ⏳ Pending |
| 06 | [Netflix Business Insights Report](./Task-6-Business-Insights/) | Advanced | ⏳ Pending |

### Task 1 results

The cleaning script retained all 8,790 records across 10 columns and standardized 2,876 cells. The export contains 6,126 movies and 2,664 TV shows. The script verified the saved CSV against the cleaned table.

[Cleaning report](./Task-1-Data-Cleaning/Outputs/Cleaning_Report.txt) · [Execution screenshots](./Task-1-Data-Cleaning/Screenshots/)

### Task 2 results

The content type analysis dashboard compares 8,790 Netflix titles using a horizontal bar chart and a donut chart.

| Content Type | Total Titles | Percentage |
|---|---:|---:|
| Movies | 6,126 | 69.69% |
| TV Shows | 2,664 | 30.31% |
| **Total** | **8,790** | **100%** |

Movies account for approximately seven out of every ten titles in the supplied catalog, exceeding TV shows by 3,462 titles.

[View Dashboard](./Task-2-Content-Type-Analysis/Outputs/Content_Type_Dashboard.png) | [Summary Report](./Task-2-Content-Type-Analysis/Outputs/Summary_Report.txt) | [Screenshots](./Task-2-Content-Type-Analysis/Screenshots/)

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python and Pandas | Cleaning and analysis |
| NumPy | Numerical calculations |
| Matplotlib and Seaborn | Statistical charts |
| Plotly and Streamlit | Interactive charts and dashboards |
| Jupyter Notebook | Exploratory analysis |
| Visual Studio Code | Development |
| Git and GitHub | Version control |

## Dataset Information

Auspify Technologies supplied the Netflix dataset. Both CSV files stay local under the repository's `*.csv` ignore rule. Reproducing the results requires an authorized copy of the original file.

| Column | Description |
|---|---|
| show_id | Unique content identifier |
| type | Movie or TV Show |
| title | Content name |
| director | Director credits |
| country | Production country or countries |
| date_added | Date added to Netflix |
| release_year | Original release year |
| rating | Maturity classification |
| duration | Runtime or season count |
| listed_in | Genres and categories |

## Project Structure

| Path | Contents |
|---|---|
| Dataset/Original/Dataset.csv | Unmodified local input |
| Dataset/Cleaned/Netflix_Cleaned.csv | Local output for later tasks |
| Task folders linked above | One folder for each assignment |
| requirements.txt | Python dependencies |
| .gitignore | Local files excluded from Git |

Each task folder contains a README for methods and findings, Source-Code for scripts or notebooks, Outputs for reports or charts, and Screenshots for execution evidence.

## Installation and Setup

Run these commands in Windows PowerShell for a new checkout.

```powershell
git clone https://github.com/priyanshu018-dev/Auspify-Python-Data-Analysis-Internship.git
Set-Location Auspify-Python-Data-Analysis-Internship
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
New-Item -ItemType Directory -Force -Path "Dataset\Original","Dataset\Cleaned"
```

Place the supplied file at **Dataset/Original/Dataset.csv**. Run Task 1 from the repository root.

```powershell
python .\Task-1-Data-Cleaning\Source-Code\clean_netflix.py
```

## Development Standards

Preserve the original data, document cleaning decisions, validate exports and keep scripts, reports and execution screenshots organized by task.

## Author

**[Priyanshu Mohanty](https://github.com/priyanshu018-dev)**  
B.Tech - Computer Science and Engineering  
Institute of Technical Education and Research (ITER)  
Siksha 'O' Anusandhan (SOA), Bhubaneswar, Odisha

## Acknowledgement

I thank Auspify Technologies for providing the dataset and practical assignments for this internship.
