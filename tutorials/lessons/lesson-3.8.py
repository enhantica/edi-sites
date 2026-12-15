"""3.8. Time-of-flight data."""
# %% [markdown]
# # 3.8. Time-of-flight data
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.8/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.8/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Read time of flight and d spacing.
# - Recognise a TOF instrument and the Jorgensen–Von Dreele profile.

# %% [markdown]
# ## Starting state
#
# The silicon example measured on SEPD, by time of flight.
#
# - Case `pd-neut-tof_si-sepd`: `analysis/analysis.edi`, `experiments/sepd.edi`, `project.edi`, `structures/si.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the silicon example.

# %%
path = edi.download_data('pd-neut-tof_si-sepd', destination='data')
project = edi.Project.load(path)
experiment = project.experiments['sepd']

# %% [markdown]
# <a id="step-02"></a>2. Inspect the time-of-flight coordinate. The 5600 measured points run from 2000 to 29995 µs. The tallest measured point is at 23435 µs, on the Si 111 peak.

# %%
tof = experiment.data.time_of_flight
measured = experiment.data.intensity_meas
print(f'{len(tof)} points from {tof[0]:.0f} to {tof[-1]:.0f} µs')
# The tallest measured point, on the Si 111 peak
top = max(range(len(measured)), key=measured.__getitem__)
print(f'tallest measured point: {tof[top]:.0f} µs')
# The chart shows in a notebook front end that renders HTML, such as JupyterLab or VS Code.
project.display.pattern('sepd')

# %% [markdown]
# <a id="step-03"></a>3. Inspect d spacing. The same points run from d = 0.2675 to 4.0150 Å, and the tallest one sits at d = 3.136 Å. That is a measured grid point. The calculated Si 111 reflection is at 3.1356 Å, in the reflection table.

# %%
d = experiment.data.d_spacing
print(f'd from {d[0]:.4f} to {d[-1]:.4f} Å')
print(f'tallest measured point: d = {d[top]:.4f} Å')
# The calculated reflections; the first is Si 111
refln = experiment.refln
print(f'Si {refln.index_h[0]}{refln.index_k[0]}{refln.index_l[0]}: '
      f'd = {refln.d_spacing[0]:.4f} Å, TOF = {refln.time_of_flight[0]:.0f} µs')

# %% [markdown]
# <a id="step-04"></a>4. Identify the d-to-TOF coefficients. TOF = offset + linear · d + quadratic · d² + reciprocal / d. Here the offset is 0 µs, linear 7476.91 µs/Å, quadratic −1.54 µs/Å² and reciprocal 0 µs·Å. The linear term carries most of it: Si 111 at 3.1356 Å lands near 23430 µs.

# %%
instrument = experiment.instrument
print(instrument.calib_d_to_tof_offset)
print(instrument.calib_d_to_tof_linear)
print(instrument.calib_d_to_tof_quadratic)
print(instrument.calib_d_to_tof_reciprocal)

# %% [markdown]
# <a id="step-05"></a>5. Identify the peak profile. The experiment uses `tof_jorgensen_von_dreele`, a time-of-flight peak shape with a sharp rise and a slower decay. In the Python list, the asterisk marks the profile the experiment uses.

# %%
experiment.peak_profile.show_supported()

# %% [markdown]
# <a id="step-06"></a>6. Run the prepared fit. The fit ends with **Success** and a reduced χ² of about 3.61.

# %%
project.analysis.fit()
# The results table needs the same HTML front end as the chart.
project.display.fit.results()

# %% [markdown]
# <a id="step-07"></a>7. Inspect the fitted offset and the held linear coefficient. The offset was free and moved from 0 to −8.416 µs, with an s.u. of 0.082 µs. The linear coefficient was fixed, so it still reads 7476.91 µs/Å. A change of the offset moves every calculated peak by the same time on the TOF axis: here 8.4 µs earlier. On the d axis, which is converted from TOF with these coefficients, it moves the measured points by 8.4 µs ÷ 7476.91 µs/Å, about 0.001 Å.

# %%
print(instrument.calib_d_to_tof_offset)
print(instrument.calib_d_to_tof_linear)

# %% [markdown]
# ## Result
#
# - The tallest measured point is at 23435 µs, or d = 3.136 Å. The calculated Si 111 reflection is at d = 3.1356 Å.
# - The fitted offset is `-8.416(82)` µs and the held linear coefficient `7476.91` µs/Å. On the command line they are `_instrument.calib_d_to_tof_offset` and `_instrument.calib_d_to_tof_linear` in `si/experiments/sepd.edi`.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.9. Calibrate with a standard](https://easydiffraction.org/python/tutorials/lessons/3.9/)
