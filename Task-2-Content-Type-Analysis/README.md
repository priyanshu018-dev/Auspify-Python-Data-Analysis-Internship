# Task 2 - Content Type Analysis Dashboard

[Dashboard](Outputs/Content_Type_Dashboard.png) · [Summary report](Outputs/Summary_Report.txt) · [Python source](Source-Code/content_dashboard.py)

## Which format accounts for more titles?

Movies account for 6,126 of the 8,790 titles (69.69%). TV shows account for 2,664 (30.31%). The difference is 3,462 titles, or 39.39 percentage points calculated before rounding.

![Movie and TV show counts and shares](Outputs/Content_Type_Dashboard.png)

## Method

Each distinct show ID represents one catalog entry. A TV show counts once regardless of the number of seasons. The script checks IDs and content types before comparing counts with a horizontal bar chart and shares with a donut chart. Each share equals the format count divided by the total number of titles.

The figures describe the supplied catalog. They cannot establish which format attracts more viewers.

## Reproduce

Use the Task 1 export at `Dataset/Cleaned/Netflix_Cleaned.csv`. From the repository root with Python 3.12, Pandas, Matplotlib and Seaborn 0.13 or later installed, run

```powershell
python .\Task-2-Content-Type-Analysis\Source-Code\content_dashboard.py
```

The script regenerates both files in Outputs. The reference figures above come from the Task 1 cleaning report. CSV files stay local.
