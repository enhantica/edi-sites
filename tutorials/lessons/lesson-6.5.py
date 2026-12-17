"""6.5. Sequential fits."""
# %% [markdown]
# # 6.5. Sequential fits
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.5/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.5/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.4. Fit quality and the report](https://easydiffraction.org/python/tutorials/lessons/3.4/)
#
# ## What you will learn
#
# - Fit a scan template.
# - Run sequential fits.
# - Read a parameter's evolution.

# %% [markdown]
# ## Starting state
#
# Use the LATP catalogue start. It links its 73 scan files, `latp_240.dat` to `latp_312.dat`, which are downloaded when they are needed, 11.3 MB in all.
#
# - Case `pd-xray-cwl_latp-bm01_scan`: `analysis/analysis.edi`, `experiments/bm01.edi`, `project.edi`, `structures/alpo4_c2221.edi`, `structures/alpo4_p63mc.edi`, `structures/latp.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied LATP case.

# %%
import csv
from pathlib import Path

path = edi.download_data('pd-xray-cwl_latp-bm01_scan', destination='data')
project = edi.Project.load(path)
print(project.metadata.title)
print(project.structures.names, project.experiments.names)

# %% [markdown]
# <a id="step-02"></a>2. Load the supplied scan folder. The example comes with its scan declared: a link to 73 files in the data collection, and a file pattern. The first fit downloads the files.

# %%
# The scan comes declared: a link to 73 files, read by this pattern
scan = project.analysis.sequential_fit
lines = Path(project.location, 'experiments/bm01.edi').read_text().splitlines()
print(scan.file_pattern, *[line for line in lines if line.startswith('_data_source')], sep='\n')

# %% [markdown]
# <a id="step-03"></a>3. Select the template dataset. The template is `latp_312.dat`, the last file by name. The scan runs in reverse, from `latp_312.dat` down to `latp_240.dat`.

# %%
# The template is latp_312.dat; reverse True fits the files from 312 down to 240
print('template', project.analysis.template_file, 'reverse', scan.reverse)

# %% [markdown]
# <a id="step-04"></a>4. Fit the template. The template fits 3114 of the 3163 points it loads: the others are in the excluded regions, 0° to 3.8° and 62.3° to 180°. The s.u. in these files are tiny, about 1800 on an intensity near 10⁹. The reduced χ², about 1.42×10⁸, compares the misfit with the s.u.: the typical misfit is about 12000 times the s.u., the square root of 1.42×10⁸. It grows as the s.u. shrink, so here it says that the s.u. are much smaller than the misfit, not how good the model is. Rwp, about 4.5 %, also weighs each point by its s.u., but one common factor on every s.u. cancels in its ratio: it depends only on how the s.u. compare from point to point. Rp, about 3.9 %, does not use the s.u.: it is the sum of |measured − calculated| over the sum of measured. Judge the fit by Rwp and Rp together with the residual, whose largest value, about 1.0×10⁸, is on the tallest peak near 11.07°.

# %%
# Fit the template alone: set the mode to single
project.analysis.fitting_mode = 'single'
template = project.analysis.fit()
# The results view is HTML that loads a library from the internet. Open the notebook
# in Jupyter or VS Code with an internet connection to see it.
project.display.fit.results()
# The fitted range is 3.8° to 62.3°: outside it are the excluded regions
data = project.experiments['bm01'].data
fitted = [i for i, x in enumerate(data.two_theta) if 3.8 < x < 62.3]
print(len(data.two_theta), 'points loaded,', len(fitted), 'fitted')
# The s.u. are tiny next to the intensity: here at the tallest peak
tallest = max(fitted, key=lambda i: data.intensity_meas[i])
print('2θ', data.two_theta[tallest], 'intensity', data.intensity_meas[tallest], 's.u.', data.intensity_meas_su[tallest])
# The reduced χ² is huge because the s.u. are tiny; Rwp, about 4.5 %, stays the same
# if every s.u. is multiplied by one factor
print('reduced χ²', f'{template.reduced_chi_square:.3g}', 'Rwp', round(template.rwp * 100, 2), '%')
# Rp does not use the s.u.: about 3.9 %
misfit = [abs(data.intensity_meas[i] - data.intensity_calc[i]) for i in fitted]
print('Rp', round(100 * sum(misfit) / sum(data.intensity_meas[i] for i in fitted), 2), '%')
# The largest misfit, about 1.0e8, is on the tallest peak near 11.07°
worst = fitted[misfit.index(max(misfit))]
print('largest misfit', f'{max(misfit):.3g}', 'at 2θ', data.two_theta[worst])
# Save the fitted template, as the command line does: the scan starts from the saved values
project.save_as('latp')

# %% [markdown]
# <a id="step-05"></a>5. Select the series fitting mode. **Mode** has three choices for a scan. **Independent: each from the same start** fits every file from the template's values. **Sequential: each from the previous** starts each file from the fit of the file before it. **Joint: all patterns as one fit** fits all the files together as one fit. This lesson uses the sequential mode, which follows a slow change through the scan.

# %%
# Each file in turn, starting from the template: set the mode back to sequential
project.analysis.fitting_mode = 'sequential'
print(project.analysis.fitting_mode)

# %% [markdown]
# <a id="step-06"></a>6. Run the scan. All 73 fits converge and give one result row each, so the scan covers every file. That says nothing about how well the model fits. As for the template, the reduced χ² is huge because the s.u. are tiny. Read Rwp, between about 2.8 % and 4.7 %, and Rp, between about 2.5 % and 4.0 %, which does not use the s.u. Each file also has 195 points with intensity −1 and s.u. 0, 14235 in all. They mark angles with no data, all below 3.7°, inside the excluded region; the scan skips them and lists them in `analysis/scan-notes.csv`.

# %%
project.analysis.fit()
rows = list(csv.DictReader(open(Path(project.location, 'analysis/results.csv'), encoding='utf-8')))
rwp = [float(row['fit_result.r_wp']) * 100 for row in rows]
print(len(rows), 'files,', sum(row['fit_result.success'] == 'True' for row in rows), 'converged')
print(f'Rwp range {min(rwp):.1f} % to {max(rwp):.1f} %')
# Rp does not use the s.u.; read it with Rwp for the fit quality of the scan
rp = [float(row['fit_result.r_p']) * 100 for row in rows]
print(f'Rp range {min(rp):.1f} % to {max(rp):.1f} %')
# The points with a negative intensity the scan skipped, file by file
notes = list(csv.DictReader(open(Path(project.location, 'analysis/scan-notes.csv'), encoding='utf-8')))
print(sum(int(note['negative_points']) for note in notes), 'points with a negative intensity skipped')

# %% [markdown]
# <a id="step-07"></a>7. Select a parameter in Evolution. This step prints a sample of the evolution: the cell length a of `alpo4_c2221`, in Å, at the first three and the last three files. The Evolution view and `results.csv` hold all 73 values.

# %%
# results.csv has one column per fitted parameter: the Evolution chart plots one
print([name for name in rows[0] if name.endswith('cell.length_a')])
# alpo4_c2221.cell.length_a in Å, with its s.u., at the first and last three files
for row in rows[:3] + rows[-3:]:
    print(row['file_path'], row['alpo4_c2221.cell.length_a'], row['alpo4_c2221.cell.length_a.uncertainty'])
project.display.fit.series()

# %% [markdown]
# <a id="step-08"></a>8. Check the scan coverage. This step proves the coverage: one result row for each of the 73 files, each one converged.

# %%
# One row per file: 73 rows, every one converged; the first and the last file
print(len(rows), 'rows')
print(rows[0]['file_path'], rows[0]['fit_result.success'])
print(rows[-1]['file_path'], rows[-1]['fit_result.success'])

# %% [markdown]
# <a id="step-09"></a>9. Save the project.

# %%
# Save the project with its scan results as a new folder named latp_scan
project.save_as('latp_scan')
print(sorted(p.name for p in Path('latp_scan/analysis').iterdir()))

# %% [markdown]
# ## Result
#
# - Check the scan's coverage and its fit quality separately.
# - Coverage: the saved `latp_scan/analysis/results.csv` has 73 result rows. Line 2 records `latp_312.dat` and line 74 `latp_240.dat`, each with its full path in edi's data cache, both with success True.
# - Fit quality: Rwp from about 2.8 % to 4.7 % and Rp from about 2.5 % to 4.0 % over the scan, the `fit_result.r_wp` and `fit_result.r_p` columns, with the template's largest misfit on the tallest peak near 11.07°. The reduced χ² is about 10⁷ to 10⁸ because the uncertainties in these files are tiny: it says that they are much smaller than the misfit, not how good the model is.
# - Each file has 195 points with intensity −1 and no s.u., 14235 in all, which the scan skips and lists in `latp_scan/analysis/scan-notes.csv`.

# %% [markdown]
# ## Next
#
# [6.6. Series of joint fits](https://easydiffraction.org/python/tutorials/lessons/6.6/)
