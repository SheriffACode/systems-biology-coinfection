"""Build a figure index or put exported panels and digitized points side by side.

Run python compare_results.py to generate a qualitative study comparison.
Pass --panels DIRECTORY containing the exported Fall 2024 report images to
include the original charts. Add --points results/points.csv to plot selected
coordinates in their original axis units. Requires NumPy and Matplotlib.
"""
import argparse
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from textwrap import fill

# The summaries below are qualitative interpretations of the course report.
# They should never be treated as digitized or independently simulated values.
SECTIONS = [
    ("Single infections", "The reference plots track the two infections separately. The timing and shapes of their curves differ in the study.", ["V1only.png","V2only.png"]),
    ("Shared target cells", "The co-infection comparison shows how trajectories change when the two modeled infections share a cell population.", ["V1andV2.png","comparison1.png"]),
    ("Immune response", "The report describes a two-phase decline and lower modeled burdens when the adaptive response is included.", ["IR+AIR.png","withAdaptive.png"])
]


def make_index(out):
    fig,ax=plt.subplots(figsize=(10,5.4))
    ax.set_axis_off()
    ax.text(.02,.94,"What changed between comparisons?",fontsize=19,weight="bold",color="#17343b")
    for j,(title,summary,files) in enumerate(SECTIONS):
        y=.78-j*.265
        ax.axhline(y+.065,color="#bdd4cf",lw=1)
        ax.text(.02,y,title,va="top",weight="bold",fontsize=11,color="#136862")
        ax.text(.34,y,fill(summary,65),va="top",fontsize=11,linespacing=1.4)
    ax.text(.02,.025,"Team Purple   /   Fall 2024 systems biology   /   Qualitative report summary",fontsize=9,color="#496368")
    fig.tight_layout()
    fig.savefig(out/"comparison_guide.png",dpi=170)
    plt.close(fig)


def make_panels(folder,out):
    paths={p.name.casefold():p for p in folder.iterdir() if p.is_file()}
    found=[(title,paths[name.casefold()]) for title,_,files in SECTIONS for name in files if name.casefold() in paths]
    if not found:
        raise ValueError("No report figures found. Check the filenames in SECTIONS.")
    fig,axs=plt.subplots((len(found)+1)//2,2,figsize=(12,4*((len(found)+1)//2)),squeeze=False)
    for ax in axs.flat:
        ax.axis("off")
    for ax,(title,p) in zip(axs.flat,found):
        ax.imshow(plt.imread(p))
        ax.set_title(f"{title} | {p.stem}")
    fig.tight_layout()
    fig.savefig(out/"assembled_panels.png",dpi=180)
    plt.close(fig)


def plot_points(path,out):
    with path.open(encoding="utf-8-sig") as f:
        data=list(csv.DictReader(f))
    if not data:
        raise ValueError("No digitized points")
    fig,ax=plt.subplots(figsize=(7,4))
    for name in sorted({r["series"] for r in data}):
        xy=sorted((float(r["x"]),float(r["y"])) for r in data if r["series"]==name)
        ax.plot(*zip(*xy),"o-",label=name)
    ax.legend(frameon=False)
    ax.set(title="Digitized values from the selected figure",xlabel="Source x units",ylabel="Source y units")
    fig.tight_layout()
    fig.savefig(out/"digitized_series.png",dpi=170)
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=Path("results"))
    p.add_argument("--panels",type=Path)
    p.add_argument("--points",type=Path)
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    make_index(args.out)
    if args.panels:
        make_panels(args.panels,args.out)
    if args.points:
        plot_points(args.points,args.out)
