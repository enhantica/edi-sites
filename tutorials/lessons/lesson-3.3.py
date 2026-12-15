"""3.3. Your first fit."""
# %% [markdown]
# # 3.3. Your first fit
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.3/)
#
# **Before this** [3.1. Load powder data and set the experiment](https://easydiffraction.org/python/tutorials/lessons/3.1/), [3.2. Background and excluded regions](https://easydiffraction.org/python/tutorials/lessons/3.2/)
#
# ## What you will learn
#
# - Free parameters in stages.
# - Run a fit.
# - Read the residual.

# %% [markdown]
# ## Starting state
#
# Start from the HRPT fitting example. Its analysis keeps a constraint, `biso_Ba = biso_La`, that sets the B iso of Ba equal to that of La; lesson 3.5 builds this tie by hand. Step 1 fixes every parameter.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LBCO example and fix every parameter. The example comes with 15 free parameters. Fix them all, so that each stage below frees its own. The constraint stays: Ba follows La.

# %%
path = edi.download_data('pd-neut-cwl_lbco-hrpt', destination='data')
project = edi.Project.load(path)
structure = project.structures['lbco']
experiment = project.experiments['hrpt']
# Fix every parameter, so each stage frees its own
for parameter in project.free_parameters:
    parameter.free = False
print(len(project.free_parameters), 'free parameters')

# %% [markdown]
# <a id="step-02"></a>2. Free the scale.

# %%
experiment.linked_structures['lbco'].scale.free = True

# %% [markdown]
# <a id="step-03"></a>3. Free the 2θ offset, the zero shift.

# %%
experiment.instrument.calib_twotheta_offset.free = True

# %% [markdown]
# <a id="step-04"></a>4. Free the cell length.

# %%
structure.cell.length_a.free = True

# %% [markdown]
# <a id="step-05"></a>5. Fit the first stage. The fit varies 3 parameters and ends at reduced χ² 3.87 and Rwp 12.52 %.

# %%
project.analysis.fit()
# The results table needs a notebook front end that shows HTML output, such as JupyterLab or VS Code,
# and a network connection, because it loads its library from the web.
project.display.fit.results()

# %% [markdown]
# <a id="step-06"></a>6. Free the background intensities.

# %%
for point in experiment.background:
    point.intensity.free = True

# %% [markdown]
# <a id="step-07"></a>7. Fit the background stage. The fit varies 8 parameters and ends at reduced χ² 2.95. Its first row reads 3.88, not 3.87: reduced χ² divides by the number of points minus the number of free parameters, so it changes when the free set changes, before the fit moves anything.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-08"></a>8. Free the peak widths U, V, W and the Lorentzian width Y. Fit the Gaussian widths and the Lorentzian Y together so that the fit can use both the peak cores and their tails. The example's widths are combined, so Y holds the sample's Lorentzian size too. Keep Y fixed when the pattern shows no Lorentzian tails or the fit becomes unstable.

# %%
experiment.instrument_profile.broad_gauss_u.free = True
experiment.instrument_profile.broad_gauss_v.free = True
experiment.instrument_profile.broad_gauss_w.free = True
experiment.instrument_profile.broad_lorentz_y.free = True

# %% [markdown]
# <a id="step-09"></a>9. Fit the peak-width stage. The fit varies 12 parameters and ends at reduced χ² 2.86.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-10"></a>10. Free the isotropic displacements of La, Co and O. Ba is left out: the constraint sets its B iso equal to that of La, so it cannot be free.

# %%
# Ba follows La through the constraint, so it is not freed
for label in ('La', 'Co', 'O'):
    structure.atom_sites[label].adp_iso.free = True

# %% [markdown]
# <a id="step-11"></a>11. Fit the displacement stage. The fit varies 15 parameters and ends at reduced χ² 1.30 and Rwp 7.23 %. The stages lowered reduced χ² by different amounts: 3.87 to 2.95 for the background, 2.95 to 2.86 for the peak widths and 2.86 to 1.30 for the displacements. A large drop means the new parameters describe a real misfit; the small drop of the peak widths means they improve the fit only a little. Decide whether to go on from these changes and from the residual in the next step: stop adding parameters when a new stage no longer lowers reduced χ² clearly, the residual shows no more structure, or the new values come out with an s.u. as large as the value: the data then cannot determine them (lesson 3.5).

# %%
result = project.analysis.fit()
project.display.fit.results()
print(f"{len(result.values)} free parameters, reduced χ² {result.reduced_chi_square:.2f}, "
      f"Rwp {result.rwp:.2%}")

# %% [markdown]
# <a id="step-12"></a>12. Inspect the residual, the measured minus the calculated intensity. In the lower panel of the pattern chart the residual stays near its zero line, from about −169 to +239 counts. Its largest values sit at the tallest peak, near 39.5° in 2θ. Rwp 7.23 % is the saved `_fit_result.prof_wr_factor` 0.0722913.

# %%
two_theta = list(experiment.data.two_theta)
residual = [m - c for m, c in zip(experiment.data.intensity_meas, experiment.data.intensity_calc)]
low, high = residual.index(min(residual)), residual.index(max(residual))
print(f'Residual from {residual[low]:.0f} at {two_theta[low]}° to {residual[high]:.0f} at {two_theta[high]}°')
project.display.pattern('hrpt')

# %% [markdown]
# <a id="step-13"></a>13. Save the fitted project as lbco_hrpt_fitted. The fitted project keeps the example's constraint that ties the B iso of Ba to that of La. Lesson 3.4 reads that saved fit. Lesson 3.5 removes the tie in a copy, then builds it by hand and compares the two fits.

# %%
project.save_as('lbco_hrpt_fitted')

# %% [markdown]
# ## Result
#
# - The four stages vary 3, 8, 12 and 15 free parameters and end at reduced χ² 3.87, 2.95, 2.86 and 1.30.
# - `lbco_hrpt_fitted/analysis/analysis.edi` holds `_fit_result.n_free_parameters 15`, `_fit_result.reduced_chi_square 1.29685` and `_fit_result.prof_wr_factor 0.0722913`, which is Rwp 7.23 %.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.4. Fit quality and the report](https://easydiffraction.org/python/tutorials/lessons/3.4/)
