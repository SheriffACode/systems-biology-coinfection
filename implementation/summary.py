"""Assemble the study panels and independently test coordinate conversion."""
from pathlib import Path
import csv
import numpy as np
import compare_results as compare
from data_capture import convert

def main(out):
    compare.make_index(out)
    compare.make_panels(Path("data/panels"),out)
    with open("data/calibration_example.csv") as f:
        pts=[(r["series"],float(r["x_pixel"]),float(r["y_pixel"])) for r in csv.DictReader(f)]
    values=convert(pts,(100,700,500,100),(0,12,0,1))
    assert np.allclose([r[-2:] for r in values],[(1,.25),(3,.375),(5,.5)])
    with (out/"example_points.csv").open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["series","x_pixel","y_pixel","x","y"])
        w.writerows(values)
    with (out/"figure_index.csv").open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["comparison","image"])
        for label,_,files in compare.SECTIONS:
            for filename in files:
                if (Path("data/panels")/filename).is_file():
                    w.writerow([label,filename])
