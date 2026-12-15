"""6.6. Series of joint fits."""
# %% [markdown]
# # 6.6. Series of joint fits
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.6/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.6/)
#
# **Before this** [6.3. Several detector banks](https://easydiffraction.org/python/tutorials/lessons/6.3/), [6.4. Shared parameters](https://easydiffraction.org/python/tutorials/lessons/6.4/), [6.5. Sequential fits](https://easydiffraction.org/python/tutorials/lessons/6.5/)
#
# ## What you will learn
#
# - Run a multi-bank fit at each point of a scan.
# - Distinguish within-point bank ties from across-point sharing.

# %% [markdown]
# ## Starting state
#
# Use the WISH catalogue case `pd-neut-tof_y2cugamn4o12-wish_scan-32p`, a measured series of Y₂CuGaMn₄O₁₂ at 32 temperatures from 1 to 200 K, four bank files each. The project links its 128 files, 22.6 MB in all, which are downloaded when they are needed. The App stops the series after its first points. Python and the command line fit all 32.
#
# - Case `pd-neut-tof_y2cugamn4o12-wish_scan-32p`: `analysis/analysis.edi`, `experiments/wish.edi`, `project.edi`, `structures/y2cugamn4o12_137_513.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied WISH scan template. Use a source build for the Python notebook. In a checkout of the [EasyDiffraction source](https://github.com/enhantica/edi) that includes the public Parameter.shared property, run `pixi run core-build`. Start JupyterLab with `pixi run jupyter lab` from that checkout and use its Python kernel.

# %%
if not hasattr(edi.Parameter, "shared"):
    raise RuntimeError('Use an EasyDiffraction build with the public Parameter.shared property. See the setup instructions above.')

import csv
from pathlib import Path

path = edi.download_data('pd-neut-tof_y2cugamn4o12-wish_scan-32p', destination='data')
project = edi.Project.load(path)
print(project.metadata.title)
print(project.experiments.names)
# 32 points, four bank files each: 128 files, linked to the data collection
wish = Path(project.location, 'experiments/wish.edi').read_text(encoding='utf-8').splitlines()
print(*[line for line in wish if line.startswith('_data_source.file_count')])

# %% [markdown]
# <a id="step-02"></a>2. Load the supplied point-by-bank data. The example comes with its series declared: a link to its files in the data collection, and one file pattern for each bank. The files are downloaded when a view or the first fit needs them.

# %%
# The files come from the collection; the first experiment block holds the link
print(*[line for line in wish if line.startswith('_data_source.collection_id')])
print('mode', project.analysis.fitting_mode)

# %% [markdown]
# <a id="step-03"></a>3. Inspect the bank membership for one point.

# %%
# Point 45350: one file for each of its four banks
print(*[line.split()[1] for line in wish if line.startswith('_data_source.file_name')])
# One structure with one cell length a for all four banks...
print(project.structures['y2cugamn4o12_137_513'].cell.length_a)
# ...while each bank has its own scale
for bank in project.experiments['wish'].datasets[0].banks:
    print(bank.name, 'scale', bank.linked_structures['y2cugamn4o12_137_513'].scale.value)

# %% [markdown]
# <a id="step-04"></a>4. Inspect the bank ties within that point. The evidence for one structure within a point: the four banks are fitted together, and the structure file holds one set of cell and atom values for all of them. That structure, `y2cugamn4o12_137_513`, has the magnetic space group P4₂/nm′c′ and holds the moments too. The crystal structure `y2cugamn4o12` stays in the project but takes no part in the fit.

# %%
# Within a point the four banks are fitted together, against one structure
for bank in project.experiments['wish'].datasets[0].banks:
    print(bank.name, 'joint weight', bank.dataset_weight)
# Each bank keeps its own calibration
for bank in project.experiments['wish'].datasets[0].banks:
    print(bank.name, bank.instrument.calib_d_to_tof_linear)

# %% [markdown]
# <a id="step-05"></a>5. Run the series of joint fits. One point, four banks and 123 free parameters, takes several seconds in the App, so the whole series of 32 points takes a few minutes, longer on a slower computer. In the App the lesson stops it after its first points; Python and the command line fit it all. The first fit downloads the files that are not here yet. The fit writes `results.csv` and `results_experiments.csv` into the project's `analysis/` folder. To repeat the lesson from the start, use a new working directory. A download in the old directory can reuse its extracted project. On the command line, Ctrl+C also stops a series cleanly: the points done stay saved, and the same command resumes the series.

# %%
# All 32 points: this takes several minutes
series = project.analysis.fit()
# The results are in the project's analysis/ folder
print(sorted(p.name for p in Path(project.location, 'analysis').iterdir()))

# %% [markdown]
# <a id="step-06"></a>6. Check the coverage of all points.

# %%
# results.csv: one row per point fitted; point, reduced χ², success
rows = list(csv.DictReader(open(Path(project.location, 'analysis/results.csv'), encoding='utf-8')))
for row in rows:
    print(row['point'], row['fit_result.reduced_chi_square'], row['fit_result.success'])
# results_experiments.csv: one row per bank of each point
banks = list(csv.DictReader(open(Path(project.location, 'analysis/results_experiments.csv'), encoding='utf-8')))
first_column = list(banks[0])[0]
for point in sorted({bank[first_column] for bank in banks}):
    print(point, sum(bank[first_column] == point for bank in banks), 'bank rows')

# %% [markdown]
# <a id="step-07"></a>7. Inspect one value at several points.

# %%
# The moment of Mn3O along c and its uncertainty, point by point
name = 'y2cugamn4o12_137_513.atom_site_moment.Mn3O.crystalaxis_z'
for row in rows:
    print(row['diffrn.ambient_temperature'], 'K', row[name], row[f'{name}.uncertainty'])
# The chart is HTML that loads its plotting library from the internet. Open the notebook
# in Jupyter or VS Code with an internet connection to see it.
project.display.fit.series()

# %% [markdown]
# <a id="step-08"></a>8. Check whether it was declared shared across points. Each point still starts from the fitted values of the one before; that carries values forward but does not share them.

# %%
# Sequential: each point is fitted on its own, starting from the one before
print(project.analysis.fitting_mode)
# Nothing is shared across points: 0 shared parameters
print('shared parameters:', sum(parameter.shared for parameter in project.parameters))

# %% [markdown]
# ## Result
#
# - Check the coverage per point and per bank, and that nothing is declared shared across points.
# - The saved `analysis/results.csv` (in `wishscan` on the command line, in the downloaded project folder in Python) has 32 result rows, one per point. Line 2 records `45350` with success True and reduced χ² 40; line 4 records `45352` with success True and reduced χ² 8.5. The first point has several times the counts of the others.
# - The saved `analysis/results_experiments.csv` beside it has 128 bank rows: 4 for each of the 32 points.
# - In the App, the counts are those of the points fitted before **Stop**, four bank rows for each.
# - Within a point the four banks share one structure through the joint fit. Across points nothing is shared: the analysis has 0 shared-parameter rows, and each point starts from the values of the one before.
# - At 1 K the moment of Mn3O along c is about 2.5 μB.
# - Next, see a magnetic structure followed over temperature in lesson 6.7.

# %% [markdown]
# ## Next
#
# [6.7. Magnetic order over a temperature scan](https://easydiffraction.org/python/tutorials/lessons/6.7/)
