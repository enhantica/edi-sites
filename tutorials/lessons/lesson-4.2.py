"""4.2. Your first single-crystal fit."""
# %% [markdown]
# # 4.2. Your first single-crystal fit
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/4.2/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/4.2/)
#
# **Before this** [4.1. Load reflections and set the experiment](https://easydiffraction.org/python/tutorials/lessons/4.1/), [2.4. Displacement parameters](https://easydiffraction.org/python/tutorials/lessons/2.4/)
#
# ## What you will learn
#
# - Fit scale, an independent coordinate, ADPs and extinction.
# - Read intensity-based fit statistics.

# %% [markdown]
# ## Starting state
#
# Open a fresh HEiDi example with all 220 reflections available to the fit. The exclusions from lesson 4.1 stay in that exercise. Fix every parameter, then free them again in four stages.
#
# - Case `sc-neut-cwl_tb2ti2o7-heidi`: `analysis/analysis.edi`, `experiments/heidi.edi`, `project.edi`, `structures/tb2ti2o7.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the HEiDi fit start and fix every parameter. The example comes with 12 parameters free. The lesson frees them again in four stages, each adding to the one before: 1, 2, 10 and then 12 free parameters. This copy starts with all 220 reflections available to the fit.

# %%
path = edi.download_data('sc-neut-cwl_tb2ti2o7-heidi', destination='data')
project = edi.Project.load(path)
structure = project.structures['tb2ti2o7']
experiment = project.experiments['heidi']
# The lesson frees the parameters itself, stage by stage.
for parameter in project.free_parameters:
    parameter.free = False
print(len(project.free_parameters), 'free parameters')

# %% [markdown]
# <a id="step-02"></a>2. Free the scale. This is 1 free parameter: the scale of `tb2ti2o7`.

# %%
experiment.linked_structures['tb2ti2o7'].scale.free = True

# %% [markdown]
# <a id="step-03"></a>3. Fit the scale stage. The reduced χ² drops from 75.58 to 58.90.

# %%
project.analysis.fit()
# The results show in a notebook front end that renders HTML, such as JupyterLab or VS Code.
# Its charts load their libraries from the web, so they need an internet connection.
project.display.fit.results()

# %% [markdown]
# <a id="step-04"></a>4. Free the x coordinate of O1. O1 sits at x, 1/8, 1/8 in Fd-3m, and every other atom sits on a fixed position, so x of O1 is the only coordinate to fit. This makes 2 free parameters.

# %%
structure.atom_sites['O1'].fract_x.free = True

# %% [markdown]
# <a id="step-05"></a>5. Fit the coordinate stage. The fit starts at 59.17, not 58.90: the reduced χ² divides χ² by the reflections minus the free parameters, and there is one more free parameter now. It ends at 33.42.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-06"></a>6. Free every displacement component the site symmetry allows. These are 8 U components: U11 and U12 of Tb and Ti, U11, U22 and U23 of O1, and U11 of O2. This makes 10 free parameters.

# %%
for tensor in structure.atom_site_aniso:
    for component in (
        tensor.adp_11,
        tensor.adp_22,
        tensor.adp_33,
        tensor.adp_12,
        tensor.adp_13,
        tensor.adp_23,
    ):
        component.free = not component.symmetry_constrained

# %% [markdown]
# <a id="step-07"></a>7. Fit the displacement stage. The fit starts at 34.69 and ends at 5.93.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-08"></a>8. Free the extinction domain radius and mosaic spread. `_extinction.domain_radius` is in μm and `_extinction.mosaic_spread` in rad⁻¹. The extinction model stays `becker-coppens-mixed`, isotropic Becker-Coppens mixed. This makes 12 free parameters.

# %%
experiment.extinction.domain_radius.free = True
experiment.extinction.mosaic_spread.free = True
print('Extinction model:', experiment.extinction.type)

# %% [markdown]
# <a id="step-09"></a>9. Fit the extinction stage. The fit starts at 5.98 and converges after 3 iterations: reduced χ² 1.33 and wR(F²) 2.88 %. The results table also gives R(F²) 2.42 %.

# %%
result = project.analysis.fit()
project.display.fit.results()
print(f"{len(result.values)} free parameters, reduced χ² {result.reduced_chi_square:.2f}, "
      f"wR(F²) {result.rwp:.2%}")

# %% [markdown]
# <a id="step-10"></a>10. Inspect the misfit along Q and the agreement of measured and calculated F². The Pattern chart shows the misfit reflection by reflection along Q; Meas vs calc shows all reflections against the diagonal at once. The app shows both charts. The notebook and the command line give the Pattern reading as a list instead: the misfit of each reflection, (F² meas − F² calc) divided by its s.u., at its Q. The largest is 2 2 0 at Q 1.75 1/Å, about 8.6 s.u. above the calculated F²; the next four lie between 3 and 4.3 s.u. The **Meas vs calc** chart plots calculated values horizontally and measured values vertically. Read F or F² in the App, and F² in the notebook and command-line report. Points on the diagonal agree; after the four stages they lie close to it. R(F²) is 2.42 % and wR(F²) 2.88 %. The command line prints them as fractions, 0.0242 and 0.0288, and the report it writes holds the Meas vs calc chart.

# %%
import math

# The Pattern view along Q is in the app only. The same reading here: the misfit of each
# reflection, (F² meas − F² calc) / s.u., at its Q = 4π sinθ/λ, largest first
reflections = experiment.refln
rows = []
for row in range(len(reflections.index_h)):
    misfit = (reflections.intensity_meas[row] - reflections.intensity_calc[row]) / reflections.intensity_meas_su[row]
    q = 4 * math.pi * reflections.sin_theta_over_lambda[row]
    hkl = reflections.index_h[row], reflections.index_k[row], reflections.index_l[row]
    measured = reflections.intensity_meas[row]
    calculated = reflections.intensity_calc[row]
    rows.append((abs(misfit), q, misfit, hkl, measured, calculated))
print('Q (1/Å)  misfit  h k l  F² measured  F² calculated')
for _, q, misfit, hkl, measured, calculated in sorted(rows, reverse=True)[:5]:
    print(f'{q:7.2f} {misfit:7.2f}  ', *hkl, f'{measured:10.2f} {calculated:13.2f}')

# The measured-against-calculated chart
project.display.pattern('heidi')

# %% [markdown]
# ## Result
#
# - After the four stages: 12 free parameters, reduced χ² 1.33, R(F²) 2.42 % and wR(F²) 2.88 %.
# - The extinction model is `becker-coppens-mixed`, with the domain radius and the mosaic spread fitted.
# - On the command line, `tb/analysis/analysis.edi` holds `_fit_result.reduced_chi_square`, `_fit_result.prof_r_factor` (0.0242) and `_fit_result.prof_wr_factor` (0.0288); the report is `tb-report.html`.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [4.3. Time-of-flight single crystal](https://easydiffraction.org/python/tutorials/lessons/4.3/)
