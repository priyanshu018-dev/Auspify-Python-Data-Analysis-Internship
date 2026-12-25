"""Auspify Task 1 - Netflix data cleaning and preparation."""
from pathlib import Path
import pandas as pd

TASK = Path(__file__).resolve().parents[1]
DATA = TASK.parent / "Dataset"
SOURCE = DATA / "Original" / "Dataset.csv"
OUTPUT = DATA / "Cleaned" / "Netflix_Cleaned.csv"
REPORT = TASK / "Outputs" / "Cleaning_Report.txt"


def clean_countries(value):
    aliases = {"usa": "United States", "us": "United States",
               "uk": "United Kingdom", "united states": "United States",
               "united kingdom": "United Kingdom"}
    names = {}
    for item in value.split(","):
        name = " ".join(item.split())
        if name:
            names.setdefault(name.casefold(), aliases.get(name.casefold(), name))
    return ", ".join(dict.fromkeys(names.values())) or "Unknown"


def main():
    raw = pd.read_csv(SOURCE, dtype="string", keep_default_na=False)
    df = raw.apply(lambda column: column.str.strip())
    required = "show_id type title director country date_added release_year rating duration listed_in".split()
    if set(df.columns) != set(required):
        raise ValueError(f"Check the input columns: {list(df.columns)}")

    # Keep genuine titles intact, including titles such as 'Unknown'.
    for key in ["country", "director", "rating", "type"]:
        missing = df[key].str.lower().isin(["", "n/a", "null", "unknown", "not given", "not available"])
        df.loc[missing, key] = "Unknown"

    types = df["type"].str.lower().str.replace(r"[\s_-]+", "", regex=True)
    df["type"] = types.map({"movie": "Movie", "tvshow": "TV Show", "unknown": "Unknown"}).fillna(df["type"])
    df["country"] = df["country"].map(clean_countries)
    df["rating"] = (df["rating"].str.upper()
                    .str.replace(r"\s*-\s*", "-", regex=True)
                    .str.replace(r"^(TV|PG|NC)\s+(\w+)$", r"\1-\2", regex=True)
                    .replace({"UNKNOWN": "Unknown"}))
    df["listed_in"] = df["listed_in"].str.replace(r"\s*,\s*", ", ", regex=True)

    # Preserve source dates because numeric dates can be ambiguous.
    changes = df.ne(raw).sum()
    cleaned = df.drop_duplicates().reset_index(drop=True)
    repeated = cleaned["show_id"].duplicated(keep=False)
    review = repeated | cleaned["show_id"].eq("") | ~cleaned["type"].isin(["Movie", "TV Show"])
    review |= cleaned["rating"].str.contains(r"^\d+\s*MIN$", regex=True)
    review |= cleaned.eq("").any(axis=1)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    saved = pd.read_csv(OUTPUT, dtype="string", keep_default_na=False)
    pd.testing.assert_frame_equal(saved, cleaned.astype("string"))

    report = "\n".join([
        "Auspify | Netflix cleaning report",
        f"Input rows: {len(raw)}",
        f"Original exact duplicates: {raw.duplicated().sum()}",
        f"Duplicates removed after formatting: {len(raw)-len(cleaned)}",
        f"Verified exported rows: {len(saved)}",
        f"Rows to review: {review.sum()}",
        "Review IDs (first 20): " + ", ".join(cleaned.loc[review, "show_id"].head(20)),
        "\nCells changed before deduplication:", changes.to_string(),
        "\nRemaining blank cells:", cleaned.eq("").sum().to_string(),
        "\nUnknown labels:", cleaned[["country","director","rating","type"]].eq("Unknown").sum().to_string(),
        "\nContent types:", cleaned["type"].value_counts().to_string(),
        "\nRatings:", cleaned["rating"].value_counts().to_string()
    ])
    REPORT.write_text(report, encoding="utf-8")
    print(report)
    print("\nCSV:", OUTPUT)
    print("Report:", REPORT)


if __name__ == "__main__":
    main()
