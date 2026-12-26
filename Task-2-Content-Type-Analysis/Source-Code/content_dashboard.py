"""Compare movie and TV show counts in the cleaned Auspify catalog."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

TASK = Path(__file__).resolve().parents[1]
CSV = TASK.parent / "Dataset" / "Cleaned" / "Netflix_Cleaned.csv"
OUTPUT = TASK / "Outputs"
LABELS = ["Movies", "TV shows"]
COLORS = ["#D5394F", "#147875"]
INK = "#152438"


def counts(path):
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}. Run the Task 1 cleaning script first.")
    data = pd.read_csv(path, usecols=["show_id", "type"], dtype=str, keep_default_na=False)
    ids = data["show_id"].str.strip()
    kinds = data["type"].str.strip()
    if data.empty or ids.eq("").any() or ids.duplicated().any():
        raise ValueError("Expected a nonempty catalog with unique, nonblank show IDs.")
    unexpected = set(kinds) - {"Movie", "TV Show"}
    if unexpected:
        raise ValueError(f"Review unexpected content types: {sorted(unexpected)}")
    return [int(kinds.eq(kind).sum()) for kind in ("Movie", "TV Show")]


def export(values, folder):
    total = sum(values)
    shares = [100 * n / total for n in values]
    gap = abs(values[0] - values[1])
    leader = LABELS[0 if values[0] > values[1] else 1]
    finding = (f"{leader} lead by {gap:,} titles" if gap else "Both formats have equal counts")
    comparison = f"The gap is {100 * gap / total:.2f} percentage points."
    report = "\n".join([
        "Netflix | Content type analysis", f"Total titles: {total:,}",
        *[f"{label}: {n:,} ({p:.2f}%)" for label,n,p in zip(LABELS,values,shares)],
        "", finding + ".", comparison,
        "Each unique show ID counts once. A series counts once regardless of season count.",
        "These shares describe catalog availability. Viewing preferences require audience data."
    ])
    folder.mkdir(exist_ok=True, parents=True)
    sns.set_theme(style="white", font="DejaVu Sans")
    fig = plt.figure(figsize=(12, 6.75), facecolor="#F4F6FA")
    def label(x, y, message, size, color=INK, weight="normal"):
        fig.text(x, y, message, fontsize=size, color=color, weight=weight)
    label(.055,.918,"AUSPIFY    /    NETFLIX CATALOG                                        TASK 02",11,COLORS[0],"bold")
    label(.055,.823,"Movies and TV shows",28,weight="bold")
    label(.055,.763,f"{total:,} titles in the cleaned catalog    /    One record per title ID",13)
    label(.055,.657,"Title count",15,weight="bold")
    label(.636,.657,"Share of catalog",15,weight="bold")
    bar = fig.add_axes([.146,.344,.365,.25],facecolor="none")
    sns.barplot(x=values,y=LABELS,hue=LABELS,palette=COLORS,legend=False,
                orient="h",ax=bar,saturation=1,width=.48,dodge=False)
    bar.set_xlim(0,max(values)*1.23)
    bar.set_xticks([])
    bar.tick_params(axis="y",labelsize=12,colors=INK)
    for i,n in enumerate(values):
        bar.text(n+max(values)*.035,i,f"{n:,}",va="center",color=INK,weight="bold")
    sns.despine(ax=bar,left=True,bottom=True)
    ring = fig.add_axes([.566,.305,.203,.31])
    ring.pie(values,colors=COLORS,startangle=90,counterclock=False,
             wedgeprops={"width":.31,"edgecolor":"#F4F6FA","linewidth":2})
    ring.text(0,0,f"{total:,}",ha="center",va="center",weight="bold",color=INK,fontsize=15)
    for i,p in enumerate(shares):
        label(.78,.52-i*.135,LABELS[i],11,COLORS[i],"bold")
        label(.78,.463-i*.135,f"{p:.2f}%",19,weight="bold")
    fig.add_artist(plt.Line2D([.055,.945],[.266,.266],transform=fig.transFigure,color="#CCD6E0"))
    label(.055,.178,finding,18,weight="bold")
    label(.055,.112,comparison+" Counts measure availability, not viewing activity.",12)
    label(.055,.045,"Source   /   Netflix_Cleaned.csv      •      Priyanshu Mohanty",9,"#526279")
    fig.savefig(folder / "Content_Type_Dashboard.png",dpi=200)
    plt.close(fig)
    (folder / "Summary_Report.txt").write_text(report+"\n",encoding="utf-8")
    print(report)


if __name__ == "__main__":
    export(counts(CSV), OUTPUT)
    print("Saved to", OUTPUT)
