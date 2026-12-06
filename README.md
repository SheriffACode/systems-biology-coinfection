# Systems Biology - Comparing Single Infections and Co-infection

**How does the interpretation of a model change when two infections are considered together?** In this Fall 2024 Georgia State University project, Team Purple compared separate influenza and SARS-CoV-2 trajectories with a shared-target model and examined how the immune response affected the resulting curves.

[Source code](implementation/) · [Original project panels](data/panels/) · [Results](results/) · [Course background](course-materials/)

## Read the final project figures

The first two panels show the individual reference cases. Use the time and response scales on each axis before comparing their peaks. The combined figure then shows how the trajectories changed in the joint comparison.

![First single-infection reference](data/panels/V1only.png)
![Second single-infection reference](data/panels/V2only.png)
![Original comparison panel](data/panels/V1andV2.png)

The team report described a two-stage decline when the adaptive response was represented. That interpretation comes from the original mathematical study. These figures do not establish a clinical effect.

## Run it on GitHub

[Open Run project](https://github.com/SheriffACode/systems-biology-coinfection/actions/workflows/run-project.yml) and select **Run workflow** on `main`. Open the completed run and download the results under **Artifacts**. The workflow runs figure assembly and a three-point calibration check. It has read-only access to the repository. If you are visiting the project, fork it and run the workflow from the Actions tab of your fork.

For a local run, use Python 3.11 in a fresh environment at the repository root.

```bash
python -m pip install -r requirements.txt
python run.py
```

[run.py](run.py) writes to `outputs/`. The [saved results](results/) remain available for comparison.

## How the code connects to the report

The project archive contains the original [capture notebook](implementation/Data_capture.ipynb) and exported plots. The model solver was absent. The [figure script](implementation/compare_results.py) assembles the three saved panels into one view. It uses the images directly and does not simulate new curves.

[Coordinate extraction](implementation/data_capture.py) maps pixel locations on a chart with linear axes to their numerical values. It checks the bounds and draws the selected points on the source image so calibration errors are visible. Run `python implementation/data_capture.py --demo` to test on synthetic points. For a separate chart, use a CSV with `series,x_pixel,y_pixel`. Supply pixel limits in left, right, bottom, top order and axis limits in x-minimum, x-maximum, y-minimum, y-maximum order. The example CSV is a calibration test only.

## Team and contribution

Team Purple consisted of Sima Moshafi, Sheriff Akeeb, Mustapha Alhassan and Angelo Boateng. Yi Jiang is also listed on the report. My contributions included initial conditions, model development, coding, literature review and interpretation of alternative immune response models. The [coursework](course-materials/) separates the feedback exercise from the final project and identifies the instructor templates.
