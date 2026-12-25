# Task 1 - Netflix Data Cleaning & Preparation

![Status](https://img.shields.io/badge/Status-Completed-green)
![Difficulty](https://img.shields.io/badge/Difficulty-Easy-blue)

[Internship overview](../README.md) · [Python script](./Source-Code/clean_netflix.py) · [Cleaning report](./Outputs/Cleaning_Report.txt) · [Execution screenshots](./Screenshots/)

## Objective

Prepare the supplied Netflix catalog for analysis while preserving the original CSV. The main issue was missing information stored as text. A standard Pandas null check found zero missing values, even though thousands of director and country entries contained placeholders.

## Method

1. Load the CSV as text with Pandas and check the ten expected column names.
2. Trim surrounding whitespace. Convert recognized placeholders such as "Not Given" to "Unknown" in director, country, rating and type.
3. Normalize content types, country aliases, rating formats and genre separators. Preserve multiple production countries and the original date format.
4. Remove exact duplicate rows after formatting. Flag repeated or blank IDs, unexpected content types, misplaced runtimes and blank fields for review.
5. Save the cleaned CSV, read it back and compare every field with the cleaned table.

## Results

| Check | Result |
|---|---:|
| Input rows | 8,790 |
| Verified output rows | 8,790 |
| Columns | 10 |
| Exact duplicates before cleaning | 0 |
| Duplicates removed after formatting | 0 |
| Remaining blank cells | 0 |
| Rows flagged by the checks | 0 |

| Field | Changed cells | Unknown labels after cleaning |
|---|---:|---:|
| Director | 2,588 | 2,588 |
| Country | 287 | 287 |
| Title | 1 | Not measured |
| Rating | 0 | 0 |
| Type | 0 | 0 |

The script changed **2,876 cells** in total. A single record can contain several changes. No rows were removed.

## Using the cleaned data

The 6,126 movies and 2,664 TV shows account for all 8,790 records. These counts provide a check for the Task 2 dashboard. For country rankings, report the 287 unknown entries separately. Counting them as a country would distort the results.

## Reproduce the run

Follow the [repository setup instructions](../README.md#installation-and-setup). With the virtual environment active and the supplied CSV at `Dataset/Original/Dataset.csv`, run this command from the repository root.

```powershell
python .\Task-1-Data-Cleaning\Source-Code\clean_netflix.py
```

The script writes `Dataset/Cleaned/Netflix_Cleaned.csv` and `Task-1-Data-Cleaning/Outputs/Cleaning_Report.txt`. Both CSV files stay local. The report and screenshots document the run for reviewers.
