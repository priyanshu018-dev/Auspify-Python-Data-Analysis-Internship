# Auspify Technologies – Data Analysis Using Python Internship

![Python](https://img.shields.io/badge/Python-3.12.10-blue)
![Domain](https://img.shields.io/badge/Domain-Data%20Analysis-orange)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)
![Progress](https://img.shields.io/badge/Tasks%20Completed-0%2F6-red)

## Overview

This repository contains my work for the Data Analysis Using Python
Internship at Auspify Technologies.

The internship focuses on developing practical skills in data cleaning,
exploratory data analysis, data visualization, interactive dashboards,
and business reporting using a Netflix dataset.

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

## Project Objectives

- Clean and prepare datasets for reliable analysis.
- Identify missing values and data inconsistencies.
- Perform exploratory data analysis using Python.
- Analyze Netflix content distribution and release trends.
- Examine country-wise content production.
- Explore content ratings and genre preferences.
- Develop interactive visualizations and dashboards.
- Generate meaningful business insights and recommendations.

## Task Progress

| Task | Task Name | Difficulty | Status |
|---|---|---|---|
| 01 | [Netflix Data Cleaning & Preparation](./Task-1-Data-Cleaning/) | Easy | ⏳ Pending |
| 02 | [Content Type Analysis Dashboard](./Task-2-Content-Type-Analysis/) | Easy | ⏳ Pending |
| 03 | [Country-Wise Netflix Content Analysis](./Task-3-Country-Wise-Analysis/) | Medium | ⏳ Pending |
| 04 | [Trend Analysis by Release Year](./Task-4-Release-Year-Analysis/) | Medium | ⏳ Pending |
| 05 | [Content Rating & Genre Analysis](./Task-5-Rating-Genre-Analysis/) | Advanced | ⏳ Pending |
| 06 | [Netflix Business Insights Report](./Task-6-Business-Insights/) | Advanced | ⏳ Pending |

**Overall Progress: 0/6 Tasks Completed (0%)**

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboards |
| Jupyter Notebook | Exploratory analysis and documentation |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project management |

## Dataset Information

The Netflix dataset is provided by Auspify Technologies as part of
the internship program.

| Attribute | Description |
|---|---|
| Dataset Name | Dataset.csv |
| File Format | CSV |
| Total Records | 8,790 |
| Total Columns | 10 |
| Content Types | Movies and TV Shows |

### Dataset Features

| Column | Description |
|---|---|
| show_id | Unique content identifier |
| type | Movie or TV Show |
| title | Name of the content |
| director | Director associated with the content |
| country | Country associated with the production |
| date_added | Date the content was added to Netflix |
| release_year | Original release year |
| rating | Content maturity classification |
| duration | Runtime or number of seasons |
| listed_in | Content genres and categories |

The original dataset is preserved separately from processed data.
CSV files are excluded from version control. An authorized copy of
the supplied dataset is required to reproduce the analysis.

## Project Structure

```text
Auspify-Python-Data-Analysis-Internship/
│
├── Dataset/
│   ├── Original/
│   │   └── Dataset.csv
│   └── Cleaned/
│
├── Task-1-Data-Cleaning/
├── Task-2-Content-Type-Analysis/
├── Task-3-Country-Wise-Analysis/
├── Task-4-Release-Year-Analysis/
├── Task-5-Rating-Genre-Analysis/
├── Task-6-Business-Insights/
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Individual Task Structure

Each task is organized using the following structure.

```text
Task-Name/
├── Source-Code/
├── Outputs/
├── Screenshots/
└── README.md
```

| Folder | Purpose |
|---|---|
| Source-Code | Python scripts and Jupyter notebooks |
| Outputs | Generated charts, reports and analytical results |
| Screenshots | Execution and output screenshots |
| README.md | Task objectives, methodology and findings |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/priyanshu018-dev/Auspify-Python-Data-Analysis-Internship.git
```

### 2. Navigate to the Project Directory

```powershell
Set-Location Auspify-Python-Data-Analysis-Internship
```

### 3. Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Configure the Dataset

Create the dataset directories if they are missing.

```powershell
New-Item -ItemType Directory -Force -Path "Dataset\Original","Dataset\Cleaned"
```

Place the original company-provided dataset in the following location.

```text
Dataset/Original/Dataset.csv
```

### 7. Verify Dependencies

```powershell
python -m pip check
```

## Development Standards

- Follow the official internship task guidelines.
- Maintain original and readable source code.
- Preserve the original dataset.
- Document data cleaning decisions and analytical methods.
- Validate results before reporting findings.
- Maintain separate folders for each task.
- Include execution screenshots and relevant outputs.
- Use Git for version control.

## Author

**Priyanshu Mohanty**

B.Tech – Computer Science and Engineering  
Institute of Technical Education and Research (ITER)  
Siksha 'O' Anusandhan (SOA), Bhubaneswar, Odisha

- GitHub: [priyanshu018-dev](https://github.com/priyanshu018-dev)

## Acknowledgement

I would like to thank Auspify Technologies for providing this
internship opportunity and the practical assignments that support
the development of my data analysis and visualization skills.

---

*This repository is maintained as part of my Data Analysis Using
Python Internship at Auspify Technologies.*