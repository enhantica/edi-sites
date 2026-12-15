"""3.7. Automatic background estimate."""
# %% [markdown]
# # 3.7. Automatic background estimate
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.7/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.7/)
#
# **Before this** [3.2. Background and excluded regions](https://easydiffraction.org/python/tutorials/lessons/3.2/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Estimate a background from observations.
# - Repeat the estimate with a calculated model.
# - Read the domain and coefficients of a Chebyshev background and check the fitted residual.

# %% [markdown]
# ## Starting state
#
# The Herbertsmithite example measured on HRPT. You fit it once, then estimate its background twice from the same fitted pattern. Then switch to CeCoAl₃ measured on POLARIS for a Chebyshev background fit.
#
# - Case `pd-neut-cwl_hs-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/hs.edi`
# - Case `pd-neut-tof_cecoal-polaris`: `analysis/analysis.edi`, `experiments/polaris.edi`, `project.edi`, `structures/cecoal.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Herbertsmithite example and fit it. The fit ends at a reduced χ² of about 2.15. Both background estimates below then work on this one fitted pattern, so their difference comes from the estimate alone.

# %%
path = edi.download_data('pd-neut-cwl_hs-hrpt', destination='data')
project = edi.Project.load(path)
experiment = project.experiments['hrpt']
result = project.analysis.fit()
# The results table shows in a notebook front end that renders HTML, such as JupyterLab or VS Code.
project.display.fit.results()

# %% [markdown]
# <a id="step-02"></a>2. Set five anchor points for the estimate.

# %%
estimate = experiment.background_estimate
estimate.n_points = 5

# %% [markdown]
# <a id="step-03"></a>3. Select ignore for calculated peaks. **Ignore** estimates the background from the measured data alone, as if the pattern had no calculated peaks.

# %%
estimate.use_model = 'ignore'

# %% [markdown]
# <a id="step-04"></a>4. Run the first background estimate. In auto mode the points are placed afresh from these settings at every calculation, not only now. Each point has a position in degrees 2θ and an intensity in counts. Note the first point, 3.95° at 662.673 counts, and the last, 164.9° at 538.173 counts.

# %%
# In auto mode each calculation places the points afresh from these settings.
estimate.mode = 'auto'
project.calculate()
# Keep the first estimate's points (position in degrees 2θ, intensity in counts) for the comparison.
ignore_points = [(point.position, point.intensity.value) for point in experiment.background]
for position, intensity in ignore_points:
    print(position, f'{intensity:.3f}')

# %% [markdown]
# <a id="step-05"></a>5. Keep the fitted pattern for the second estimate. The second estimate uses the fit from step 1, with no new fit. In Python, `ignore_points` keeps the first estimate. On the command line, a copy of the project, `hs_subtract`, takes the second estimate, so `hs` keeps the first.

# %%
# The fit from step 1 still stands: the second estimate subtracts the same fitted peaks.
print(f'Reduced χ² of the fit from step 1: {result.reduced_chi_square:.2f}')

# %% [markdown]
# <a id="step-06"></a>6. Keep the same anchor point count. The count is still 5 from the first estimate.

# %%
print(estimate.n_points)

# %% [markdown]
# <a id="step-07"></a>7. Select subtract for calculated peaks. **Subtract** removes the fitted peaks from the measured data first, then estimates from what is left.

# %%
estimate.use_model = 'subtract'
print(estimate.model_reason)

# %% [markdown]
# <a id="step-08"></a>8. Run the second estimate. Auto mode is still on, so the calculation places the points again, now with the fitted peaks removed.

# %%
project.calculate()
for point in experiment.background:
    print(point.position, f'{point.intensity.value:.3f}')

# %% [markdown]
# <a id="step-09"></a>9. Compare the first and last estimated points. Both endpoints are lower with **Subtract**: 662.673 → 652.75 counts at 3.95° and 538.173 → 520.103 counts at 164.9°. The command line shows 520.175 for the last point, because it reads the fit back from the saved file, where the fitted values are rounded.

# %%
subtract_points = [(point.position, point.intensity.value) for point in experiment.background]
for name, points in (('ignore', ignore_points), ('subtract', subtract_points)):
    (first_x, first_y), (last_x, last_y) = points[0], points[-1]
    print(f'{name}: first {first_x}° {first_y:.3f} counts, last {last_x}° {last_y:.3f} counts')

# %% [markdown]
# <a id="step-10"></a>10. Open the CeCoAl₃ example measured on POLARIS. The POLARIS example starts with a flat background in a Chebyshev model. Keep its supplied starting parameters. In the App, on **Project → Main**, search **Examples** for `pd-neut-tof_cecoal-polaris`.

# %%
polaris_path = edi.download_data('pd-neut-tof_cecoal-polaris', destination='data')
polaris = edi.Project.load(polaris_path)
tof = polaris.experiments['polaris']

# %% [markdown]
# <a id="step-11"></a>11. Find the background type and its time-of-flight domain. In the App, open **Experiment → Main → Background** and read **Type**, **x min** and **x max**. The Chebyshev background adds polynomials of different orders. Each coefficient controls the contribution of its order. The domain maps 3001.5891 to 19004.6582 µs onto −1 to 1.

# %%
print(tof.background.type)
print(f'{tof.background_x_min:.4f} to {tof.background_x_max:.4f} µs')

# %% [markdown]
# <a id="step-12"></a>12. Read the starting coefficients and which ones vary. Each row pairs an order with a coefficient in counts. The **Coefficient** column in the App corresponds to `_background.coef` in the file. The example already frees the first 12 coefficients, so keep that selection for comparison with the FullProf reference.

# %%
for term in tof.background_terms:
    print(term.order, term.coef.value, 'free:', term.coef.free)

# %% [markdown]
# <a id="step-13"></a>13. Fit the POLARIS pattern with the first 12 background coefficients free. The fit varies 32 parameters, including 12 coefficients, and ends at reduced χ² 2.85 and Rwp 2.08 %. The FullProf 8.40 least-squares reference, using the same domain and free set, also gives 2.85 and 2.08 % at this precision.

# %%
polaris.calculate()
peak_index = min(range(len(tof.data.time_of_flight)), key=lambda i: abs(tof.data.time_of_flight[i] - 15930.377))
before_calc = tof.data.intensity_calc[peak_index]
polaris_fit = polaris.analysis.fit()
print(f'{len(polaris_fit.values)} free parameters, reduced χ² {polaris_fit.reduced_chi_square:.2f}, Rwp {polaris_fit.rwp:.2%}')

# %% [markdown]
# <a id="step-14"></a>14. Read the residual near a strong peak. At 15,930.377 µs, the residual (measured minus calculated) changes from about −91,000 to +14,600 counts. The fitted background is about 28,420 counts there. The fit also changes structural and peak parameters, so use the difference trace to find remaining errors without assigning them all to the background. A reload may warn that the fitted Al3 occupancy exceeds 1. This fit frees Al3 occupancy and reaches about 1.02, above a full site.

# %%
point = tof.data
measured = point.intensity_meas[peak_index]
after_calc = point.intensity_calc[peak_index]
print(f'TOF: {point.time_of_flight[peak_index]:.3f} µs, measured: {measured:.0f} counts')
print(f'Measured minus calculated: {measured - before_calc:,.0f} before, {measured - after_calc:,.0f} after')
print(f'Fitted background: {point.intensity_bkg[peak_index]:,.0f} counts')
print(f'Order 0: {tof.background_terms[0].coef.value:,.0f} counts')
polaris.display.pattern('polaris')

# %% [markdown]
# ## Result
#
# - Five anchor points in each estimate, from one fitted pattern. Position is in degrees 2θ, intensity in counts.
# - **Ignore**: first point 3.95° at 662.673, last point 164.9° at 538.173. On the command line these are rows `1` and `5` of `_background` in `hs/experiments/hrpt.edi`.
# - **Subtract**: first point 3.95° at 652.75, last point 164.9° at 520.103 in the App and Python. The command line saves 520.175 for the last point in `hs_subtract/experiments/hrpt.edi`, because it reads the rounded fitted values back from the saved project.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.
# - For CeCoAl₃, the 24 orders span 3001.5891–19004.6582 µs and orders 0–11 vary. The fit ends at reduced χ² 2.85 and Rwp 2.08 %, within ±0.02 and ±0.02 percentage points.
# - At 15,930.377 µs, the fitted residual is about +14,600 counts (within ±200) and the fitted background is about 28,420 counts (within ±50). The CLI recalculates from saved values, which are rounded to the reported precision.

# %% [markdown]
# ## Next
#
# [3.8. Time-of-flight data](https://easydiffraction.org/python/tutorials/lessons/3.8/)
