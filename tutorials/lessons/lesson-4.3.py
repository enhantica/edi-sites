"""4.3. Time-of-flight single crystal."""
# %% [markdown]
# # 4.3. Time-of-flight single crystal
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/4.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/4.3/)
#
# **Before this** [4.1. Load reflections and set the experiment](https://easydiffraction.org/python/tutorials/lessons/4.1/), [4.2. Your first single-crystal fit](https://easydiffraction.org/python/tutorials/lessons/4.2/)
#
# ## What you will learn
#
# - Read wavelength on individual reflections.
# - Inspect the wavelength-dependent correction in use.

# %% [markdown]
# ## Starting state
#
# Use the SENJU example with the reflection files of all six detector banks. The lesson inspects bank 1 and then fits all six banks together.
#
# - Case `sc-neut-tof_taurine-senju`: `analysis/analysis.edi`, `experiments/senju.edi`, `project.edi`, `structures/taurine.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied SENJU project.

# %%
path = edi.download_data('sc-neut-tof_taurine-senju', destination='data')
project = edi.Project.load(path)

# %% [markdown]
# <a id="step-02"></a>2. Select SENJU bank 1. Bank 1 is the bank this lesson inspects. The fit in step 6 still fits all six banks together.

# %%
experiment = project.experiments['senju'].datasets[0]

# %% [markdown]
# <a id="step-03"></a>3. Inspect its wavelength column. In time of flight each reflection is measured at its own wavelength. The first row, -4 10 -3, is at 1.1004 Å.

# %%
reflections = experiment.refln
print('h k l  wavelength (Å)')
for row in range(10):
    hkl = reflections.index_h[row], reflections.index_k[row], reflections.index_l[row]
    print(*hkl, f'{reflections.wavelength[row]:.4f}')

# %% [markdown]
# <a id="step-04"></a>4. Inspect the wavelength band. Bank 1 has 286 reflections, from 0.993 to 4.176 Å.

# %%
wavelength = reflections.wavelength
print(f'{len(wavelength)} reflections from {wavelength.min():.3f} to {wavelength.max():.3f} Å')

# %% [markdown]
# <a id="step-05"></a>5. Inspect the Larson anisotropic extinction model. Extinction weakens the strongest reflections. The Larson anisotropic model is empirical: its six coefficients, x11 to x23 (`_extinction.coefficient_11` to `_extinction.coefficient_23`), form a tensor, so the correction changes with the direction of each reflection in the crystal. As in SHELXL (Larson, 1970), it multiplies F² by [1 + 0.001 x F² λ³ / sin 2θ]^(-1/2), with x from the tensor, so it grows with λ³: at the same F² and 2θ, the extinction term at 4 Å is about 48 times that at 1.1 Å. In time of flight every reflection has its own λ, read in step 3. This example fits x11, x22 and x33, all starting at 0.

# %%
extinction = experiment.extinction
print(extinction.type)
print(extinction.coefficient_11, extinction.coefficient_22, extinction.coefficient_33)

# %% [markdown]
# <a id="step-06"></a>6. Fit all six banks together. The fit uses every bank, not only bank 1: 947 of the 1540 reflections have F² above 3 times its s.u. (`_refine_ls.threshold_sigma 3`), with 135 free parameters. The reduced χ² drops from 6566.11 to 30.27 in 4 iterations, with wR(F²) 12.19 %. The CLI keeps the fit-time statistics in `taurine-fit.txt`.

# %%
project.analysis.fit()
# The results show in a notebook front end that renders HTML, such as JupyterLab or VS Code.
# Its charts load their libraries from the web, so they need an internet connection.
project.display.fit.results()

# %% [markdown]
# <a id="step-07"></a>7. Save the project and inspect the bank 1 extinction result. Bank 1 keeps the `larson-anisotropic` model, with x11 0.0584(36), x22 0.0139(15) and x33 0.0076(15). The command line fit has already saved the project. Its `_fit_result` rows in `analysis/analysis.edi` agree with the fit of step 6: 947 reflections above the threshold and a reduced χ² of 30.27.

# %%
from pathlib import Path

project.save_as('taurine_senju')
saved = edi.Project.load('taurine_senju')
extinction = saved.experiments['senju'].datasets[0].extinction
print(extinction.type)
for coefficient in (extinction.coefficient_11, extinction.coefficient_22, extinction.coefficient_33):
    print(coefficient)
# The fit summary saved in analysis.edi
for line in Path(saved.location, 'analysis', 'analysis.edi').read_text(encoding='utf-8').splitlines():
    if line.startswith(('_fit_result.reduced_chi_square', '_fit_result.n_data_points')):
        print(line)

# %% [markdown]
# ## Result
#
# - The joint fit of the six banks: reduced χ² 30.27 and wR(F²) 12.19 %, over 947 of 1540 reflections, with 135 free parameters.
# - Bank 1 keeps `_extinction.type larson-anisotropic`, with `coefficient_11` 0.0584(36), `coefficient_22` 0.0139(15) and `coefficient_33` 0.0076(15), in the `data_senju_1` block of `experiments/senju.edi`.
# - The saved `_fit_result` rows in `analysis/analysis.edi` count the 947 reflections above the threshold and give the reduced χ² 30.27 of the fit results.
# - Independent reference: FullProf 8.40 fits the same 947 reflections, with F² above 3 times its s.u., from the same start. It converges in 40 cycles to χ² 30.1 and RF2w 12.2 %, with x11 0.0567, x22 0.0135 and x33 0.0071. Each of the 135 parameters is within 0.6 s.u. of the edi value.
# - FullProf stops just above the minimum: its own reflection list gives a reduced χ² of 30.39, and edi goes on to 30.27. FullProf prints the s.u. of the scales and the extinction terms at a fifth, because this input gives them a codeword coefficient of 0.20. How the reference was made: [`PROVENANCE.md`](https://github.com/enhantica/edi/blob/main/docs/user/cli/sc-neut-tof_taurine-senju/PROVENANCE.md).
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/)
