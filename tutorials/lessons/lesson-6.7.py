"""6.7. Magnetic order over a temperature scan."""
# %% [markdown]
# # 6.7. Magnetic order over a temperature scan
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.7/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.7/)
#
# **Before this** [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/), [6.5. Sequential fits](https://easydiffraction.org/python/tutorials/lessons/6.5/)
#
# ## What you will learn
#
# - Fit the template of a scan at its lowest temperature, magnetic moments included.
# - Run a sequential fit up in temperature, stop it and resume it.
# - Read the cobalt moments against temperature and locate the loss of magnetic order.

# %% [markdown]
# ## Starting state
#
# Use the D20 catalogue case `pd-neut-cwl_cosio-d20_scan-213f`: Co₂SiO₄ measured on cooling from 497.4 K to 2.3 K, 213 patterns, with its magnetic model. The whole scan is fitted: it takes about one minute on the computer used for the numbers below.
#
# - Case `pd-neut-cwl_cosio-d20_scan-213f`: `analysis/analysis.edi`, `experiments/d20.edi`, `experiments/d20_scan/01_{001..213}_*.dat (213 files, in cooling order)`, `project.edi`, `structures/cosio.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied Co₂SiO₄ scan.

# %%
import csv
from pathlib import Path

path = edi.download_data('pd-neut-cwl_cosio-d20_scan-213f', destination='data')
project = edi.Project.load(path)
print(project.metadata.title)
print(project.structures.names, project.experiments.names)

# %% [markdown]
# <a id="step-02"></a>2. Inspect the scan and its direction. The scan was measured on cooling, so its file names run from 497.4 K down to 2.3 K. Reverse fits them from the last name up: from 2.3 K, where the magnetic peaks are strongest, towards high temperature. Each file gives its temperature on its `TEMP` line, which the scan reads into its results.

# %%
scan = project.analysis.sequential_fit
files = sorted(Path(project.location, scan.data_dir).glob(scan.file_pattern))
print(scan.data_dir, len(files), 'files, reverse', scan.reverse)
# Reverse: the last file by name, at 2.3 K, is fitted first
print('first fitted', files[-1].name, 'last fitted', files[0].name)

# %% [markdown]
# <a id="step-03"></a>3. Fit the template at 2.3 K. Fit the first pattern on its own to give the scan a starting model. The template varies 44 parameters, including the cobalt moments. Co1 can point in any direction. Symmetry restricts the Co2 moment to the b axis. Lesson 5.1 runs a prepared fit of this pattern. The scan starts from the 44-parameter model here.

# %%
project.analysis.fitting_mode = 'single'
template = project.analysis.fit()
if not (template.success and len(template.values) == 44
        and abs(template.reduced_chi_square - 6.24) <= 0.02 and abs(template.rwp - 0.0469) <= 0.0002):
    raise ValueError('Expected a converged 44-parameter template with reduced χ² about 6.24 and Rwp about 4.69%.')
print('reduced χ²', round(template.reduced_chi_square, 2), 'Rwp', round(template.rwp * 100, 2), '%')
# The fitted moments in μB along a, b and c
for moment in project.structures['cosio'].atom_site_moment:
    components = (moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z)
    print(moment.id, [component.value for component in components])
# Save the fitted template: the scan starts from it
project.save_as('cosio')

# %% [markdown]
# <a id="step-04"></a>4. Stop the sequential fit partway through. Stopping a scan keeps the rows of the files it finished in `analysis/results.csv`. In the App press **Stop** while the fit runs. The notebook stops after 5 files. In a terminal press Ctrl+C after several files finish. The script below sends the same interrupt once the file contains at least 5 results and checks that the scan is still incomplete.

# %%
project.analysis.fitting_mode = 'sequential'
results_path = Path(project.location, 'analysis/results.csv')
finished = []
result = project.fit_sequential(
    on_file_complete=lambda *args: finished.append(args),
    should_cancel=lambda: len(finished) >= 5,
)
with results_path.open(encoding='utf-8') as stream:
    partial = list(csv.DictReader(stream))
print(result.status.name.lower(), 'after', len(partial), 'saved rows')
if not 0 < len(partial) < len(files):
    raise RuntimeError('Expected a partial scan after stopping.')

# %% [markdown]
# <a id="step-05"></a>5. Resume the scan. Start the same fit again. It starts at the first unfinished file, using the last saved fit. Compare the first and last temperatures to confirm the direction.

# %%
result = project.fit_sequential()
with results_path.open(encoding='utf-8') as stream:
    rows = list(csv.DictReader(stream))
chi2 = [float(row['fit_result.reduced_chi_square']) for row in rows]
print(len(rows), 'rows,', sum(row['fit_result.success'] == 'True' for row in rows), 'converged')
print('Reduced χ² range:', min(chi2), 'to', max(chi2))
print('First and last temperatures (K):',
      rows[0]['diffrn.ambient_temperature'], rows[-1]['diffrn.ambient_temperature'])
if rows[:len(partial)] != partial:
    raise RuntimeError('Resuming changed the rows that were already saved.')
fitted = [Path(row['file_path']).name for row in rows]
if len(rows) != 213 or sorted(fitted) != [file.name for file in files]:
    raise ValueError('Expected one result for every one of the 213 input files.')
if any(row['fit_result.success'] != 'True' for row in rows):
    raise ValueError('Expected all 213 fits to converge.')
if fitted[0] != files[-1].name or fitted[-1] != files[0].name:
    raise ValueError('Expected the scan to run from the coldest file to the hottest.')

# %% [markdown]
# <a id="step-06"></a>6. Select the Co1 moment in Evolution. Choose the size of the Co1 magnetic moment, |M|, calculated from its three components. The unit μB is the Bohr magneton. The saved table has one row per temperature, with the moment and its standard uncertainty (s.u.).

# %%
# Temperature (K), Co1 moment size (μB), and its s.u. (μB).
for row in rows[:1] + rows[-1:]:
    print(row['diffrn.ambient_temperature'], row['cosio.atom_site_moment.Co1.spherical_modulus'], row['cosio.atom_site_moment.Co1.spherical_modulus.uncertainty'])

# %% [markdown]
# <a id="step-07"></a>7. Locate the loss of magnetic order. Co₂SiO₄ orders antiferromagnetically. Its cobalt moments form opposing arrangements. The Néel temperature is where that long-range order disappears on warming. Here both fitted moments fall sharply near 52 K. By about 54 K the remaining fitted values are close to zero compared with their uncertainties. The scan locates the transition only approximately.

# %%
temperature = 'diffrn.ambient_temperature'
moment_keys = ('cosio.atom_site_moment.Co1.spherical_modulus', 'cosio.atom_site_moment.Co2.crystalaxis_y')
references = (
    (2.344, (3.18, 2.60), (0.03, 0.04)),
    (50.414, (1.86, 1.49), (0.03, 0.04)),
    (51.848, (0.78, 0.53), (0.09, 0.09)),
    (54.073, (0.30, 0.22), (0.14, 0.21)),
)
if not (abs(float(rows[0][temperature]) - 2.344) <= 0.0005
        and abs(float(rows[-1][temperature]) - 497.379) <= 0.0005):
    raise ValueError('Unexpected starting or ending temperature.')
print('Temperature (K), Co1 |M| and Co2 My (μB) with standard uncertainties')
for target, values, uncertainties in references:
    matches = [row for row in rows if abs(float(row[temperature]) - target) <= 0.0005]
    if len(matches) != 1:
        raise ValueError(f'Expected exactly one fitted row at {target} K.')
    row = matches[0]
    fitted = tuple(float(row[key]) for key in moment_keys)
    su = tuple(float(row[f'{key}.uncertainty']) for key in moment_keys)
    if not all(abs(v - ref) <= 0.05 for v, ref in zip(fitted + su, values + uncertainties, strict=True)):
        raise ValueError(f'{target} K: moments or standard uncertainties differ by more than 0.05 μB.')
    print(f'{target:.3f} K, Co1 {fitted[0]:.2f} ± {su[0]:.2f}, Co2 {fitted[1]:.2f} ± {su[1]:.2f}')

# %% [markdown]
# ## Result
#
# - The template fits 1438 of 1506 loaded points with 44 free parameters. Its reduced χ² drops from about 65.8 to 6.24 and Rwp reaches about 4.69 %.
# - Check the coverage of the scan, then read the moments against temperature.
# - The saved `analysis/results.csv` (in `cosio` on the command line and in Python) has 213 result rows, all converged. Line 2 records `experiments/d20_scan/01_213_002p3440.dat`, at 2.344 K, and line 214 `experiments/d20_scan/01_001_497p3790.dat`, at 497.379 K.
# - In `analysis/results.csv`, read Co1 |M| and Co2 My in μB. At 2.344 K they are about 3.18(3) and 2.60(4). At 50.414 K they are about 1.86(3) and 1.49(4), and at 51.848 K they are about 0.78(9) and 0.53(9). By 54.073 K they are about 0.30(14) and 0.22(21). Compare these rounded values within 0.05 μB.
# - Next, on the command line or in Python, go to lesson 7.3. Lessons 7.1 and 7.2 use the built-in assistant, which only the App has.

# %% [markdown]
# ## Next
#
# [7.3. Use your own assistant](https://easydiffraction.org/python/tutorials/lessons/7.3/)
