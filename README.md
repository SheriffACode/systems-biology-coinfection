# Modeling influenza and SARS-CoV-2 co-infection

This Fall 2024 systems biology project at Georgia State University examined how the conclusions of a mathematical model depend on the way the immune response is represented.

## Project team

Team Purple consisted of Sima Moshafi, Sheriff Akeeb, Mustapha Alhassan and Angelo Boateng. The final report also lists Yi Jiang. My contributions included the initial conditions, model development, coding, the discussion of alternative immune response models, literature review, writing and editing. The analysis was a team effort.

## Working with the figures

The report compares the single-infection and co-infection curves and describes a two-stage decline when the adaptive response is included. These are qualitative findings from the team study. The original numerical solver was unavailable, so the scripts here work with the report figures and selected points.

Install the Python packages with `python -m pip install numpy matplotlib opencv-python`. From the repository root, run

```bash
python compare_results.py
python data_capture.py --demo
```

[compare_results.py](compare_results.py) writes a qualitative guide to `results/comparison_guide.png`. [data_capture.py](data_capture.py) adapts the original `Data_capture.ipynb` for charts with linear axes. The demo uses three synthetic points to check the calibration.

### Digitize a chart

Prepare a CSV with the columns `series,x_pixel,y_pixel`, using the top-left corner of the image as the pixel origin. Replace the example numbers below with the boundaries of the chart. Give pixel positions in the order left, right, bottom, top and axis values in the order x minimum, x maximum, y minimum, y maximum.

```bash
python data_capture.py chart.png clicks.csv --pixels 100 700 500 100 --axes 0 12 0 1
python compare_results.py --points results/points.csv
```

Inspect `results/calibration_check.png` before using the digitized values. To assemble the source panels locally, pass `--panels path/to/exported_figures` to the comparison script. It recognizes `V1only.png`, `V2only.png`, `V1andV2.png`, `comparison1.png`, `IR+AIR.png` and `withAdaptive.png`.

The team manuscript, source figures, reference articles and datasets remain outside this repository.
