"""Digitize a linear-axis chart and check the calibration visually.

Adapted from Sheriff Akeeb's Fall 2024 Data_capture.ipynb. Use opencv-python,
matplotlib and numpy. Run python data_capture.py --demo for a calibration check.

For a real chart, provide a CSV with series,x_pixel,y_pixel and an image.
Example: python data_capture.py chart.png clicks.csv --pixels 100 700 500 100 --axes 0 12 0 1
Pixels are left, right, bottom, top. Axis bounds are xmin, xmax, ymin, ymax.
The origin of the pixel coordinates is the top left of the image.
"""
from pathlib import Path
import argparse
import csv
import cv2
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def convert(points,pixels,axes):
    left,right,bottom,top = pixels
    xmin,xmax,ymin,ymax = axes
    if not (left<right and top<bottom and xmin<xmax and ymin<ymax):
        raise ValueError("Use increasing axis bounds and put the bottom pixel before the top")
    def pixel_to_real_x(x):
        return xmin+(x-left)*(xmax-xmin)/(right-left)
    def pixel_to_real_y(y):
        return ymin+(bottom-y)*(ymax-ymin)/(bottom-top)
    rows=[]
    for series,px,py in points:
        if not left<=px<=right or not top<=py<=bottom:
            raise ValueError(f"Point outside calibration box: {(px,py)}")
        rows.append([series,px,py,pixel_to_real_x(px),pixel_to_real_y(py)])
    return rows


def draw(image,rows,pixels,out,demo):
    left,right,bottom,top=pixels
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    edges=cv2.Canny(cv2.GaussianBlur(gray,(5,5),0),50,150)
    # The lines are visual guides. Manually supplied clicks determine the values.
    lines=cv2.HoughLines(edges,1,np.pi/180,200)
    fig,axs=plt.subplots(1,2,figsize=(11,4.5))
    axs[0].imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    axs[0].plot([left,right,right,left,left],[bottom,bottom,top,top,bottom],color="#208080",ls="--")
    axs[0].set_title("Calibration and selected points")
    axs[0].set_axis_off()
    for name in sorted({r[0] for r in rows}):
        sample=sorted((r for r in rows if r[0]==name),key=lambda r:r[3])
        _,px,py,x,y=zip(*sample)
        axs[0].scatter(px,py,facecolors="none",edgecolors="#d57628",s=65)
        axs[1].plot(x,y,"o-",label=name)
    axs[1].legend(frameon=False)
    axs[1].set(xlabel="Horizontal axis value",ylabel="Vertical axis value",title="Digitized coordinates")
    if demo:
        fig.suptitle("Synthetic calibration check")
    fig.tight_layout()
    fig.savefig(out/"calibration_check.png",dpi=170)
    plt.close(fig)
    with (out/"points.csv").open("w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["series","x_pixel","y_pixel","x","y"])
        writer.writerows(rows)
    print("Points:",len(rows),"Candidate lines:",0 if lines is None else len(lines))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image",nargs="?")
    p.add_argument("clicks",nargs="?")
    p.add_argument("--pixels",nargs=4,type=float)
    p.add_argument("--axes",nargs=4,type=float)
    p.add_argument("--demo",action="store_true")
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    if a.demo:
        if a.image or a.clicks or a.axes or a.pixels:
            p.error("Use --demo alone or supply image data")
        img=np.full((600,800,3),255,dtype=np.uint8)
        pts=[("Test",150,400),("Test",250,350),("Test",350,300)]
        a.pixels=(100,700,500,100)
        a.axes=(0,12,0,1)
        cv2.line(img,(100,100),(100,500),(50,50,50),2)
        cv2.line(img,(100,500),(700,500),(50,50,50),2)
        for _,x,y in pts:
            cv2.circle(img,(x,y),4,(120,70,15),-1)
    else:
        if not all([a.image,a.clicks,a.pixels,a.axes]):
            p.error("Supply the chart, click table and both calibration ranges")
        img=cv2.imread(a.image)
        if img is None:
            p.error("Cannot open the chart image")
        with open(a.clicks,encoding="utf-8-sig") as f:
            pts=[(row["series"],float(row["x_pixel"]),float(row["y_pixel"])) for row in csv.DictReader(f)]
        if not pts:
            p.error("Supply at least one point")
    out=a.out or Path("demo_results" if a.demo else "results")
    out.mkdir(exist_ok=True,parents=True)
    draw(img,convert(pts,a.pixels,a.axes),a.pixels,out,a.demo)
