"""3.9. Calibrate with a standard."""
# %% [markdown]
# # 3.9. Calibrate with a standard
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.9/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.9/)
#
# **Before this** [3.8. Time-of-flight data](https://easydiffraction.org/python/tutorials/lessons/3.8/)
#
# ## What you will learn
#
# - Use a known cell as a calibration standard.
# - Fit instrument coefficients against it.

# %% [markdown]
# ## Starting state
#
# The CeO₂ example measured on PEARL. Its cell is fixed at the known value, and its prepared fit already frees the calibration coefficients.
#
# - Case `pd-neut-tof_ceo2-pearl`: `analysis/analysis.edi`, `experiments/pearl.edi`, `project.edi`, `structures/ceo2.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the CeO₂ standard example.

# %%
path = edi.download_data('pd-neut-tof_ceo2-pearl', destination='data')
project = edi.Project.load(path)
structure = project.structures['ceo2']
experiment = project.experiments['pearl']

# %% [markdown]
# <a id="step-02"></a>2. Read the fixed cell value. Cell length a is 5.4105 Å, the known value of the standard, and it is fixed. The fit then moves the calibration instead. The case file stores 5.410495, which edi shows and saves as 5.4105.

# %%
print(structure.cell.length_a)

# %% [markdown]
# <a id="step-03"></a>3. Check the instrument calibration parameters. The case already frees the offset, linear and quadratic coefficients. The reciprocal coefficient stays fixed. The prepared fit has 19 free parameters: these 3, the scale, 6 background points, 6 peak-shape terms, 2 displacement parameters and 1 absorption term.

# %%
instrument = experiment.instrument
# The four d-to-TOF coefficients; free=True marks the three the fit calibrates
print(instrument.calib_d_to_tof_offset)
print(instrument.calib_d_to_tof_linear)
print(instrument.calib_d_to_tof_quadratic)
print(instrument.calib_d_to_tof_reciprocal)
# Every free parameter of the prepared fit, 19 rows; the table shows in a notebook front end
# that renders HTML, such as JupyterLab or VS Code.
project.display.parameters.free()

# %% [markdown]
# <a id="step-04"></a>4. Run the prepared calibration fit. The fit varies 19 free parameters and ends with **Success** at a reduced χ² of about 3.88.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-05"></a>5. Inspect the fitted coefficients. The offset moved from 0 to 3.05 µs, s.u. 0.22 µs. The linear coefficient moved from 4680 to 4677.88 µs/Å, s.u. 0.56 µs/Å. The quadratic coefficient moved from 1.7621 to 1.76 µs/Å², s.u. 0.16 µs/Å².

# %%
print(instrument.calib_d_to_tof_offset)
print(instrument.calib_d_to_tof_linear)
print(instrument.calib_d_to_tof_quadratic)

# %% [markdown]
# <a id="step-06"></a>6. Save the calibrated project as `ceo2_calibrated`. The saved folder keeps the fixed cell, written as 5.4105 Å, and the three fitted coefficients. Read them back from the saved files to check.

# %%
project.save_as('ceo2_calibrated')
# Read the saved project back and check the cell and the calibration
saved = edi.Project.load('ceo2_calibrated')
print(saved.structures['ceo2'].cell.length_a)
saved_instrument = saved.experiments['pearl'].instrument
print(saved_instrument.calib_d_to_tof_offset)
print(saved_instrument.calib_d_to_tof_linear)
print(saved_instrument.calib_d_to_tof_quadratic)

# %% [markdown]
# ## Result
#
# - The saved project is the folder `ceo2_calibrated`.
# - The held standard cell: `_cell.length_a 5.4105` (Å) in `ceo2_calibrated/structures/ceo2.edi`.
# - The saved calibration in `ceo2_calibrated/experiments/pearl.edi`: `_instrument.calib_d_to_tof_offset 3.05(22)` (µs), `_instrument.calib_d_to_tof_linear 4677.88(56)` (µs/Å) and `_instrument.calib_d_to_tof_quadratic 1.76(16)` (µs/Å²).
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.10. X-ray data](https://easydiffraction.org/python/tutorials/lessons/3.10/)
