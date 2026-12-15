"""3.5. Correlations and ties."""
# %% [markdown]
# # 3.5. Correlations and ties
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.5/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.5/)
#
# **Before this** [2.5. Your own ties and equations](https://easydiffraction.org/python/tutorials/lessons/2.5/), [3.4. Fit quality and the report](https://easydiffraction.org/python/tutorials/lessons/3.4/)
#
# ## What you will learn
#
# - Read anticorrelation and uncertainty.
# - Use a previously learned equation to remove a weakly determined degree of freedom.
# - Compare two fits.

# %% [markdown]
# ## Starting state
#
# Use `lbco_hrpt_fitted`, the folder you saved in lesson 3.3. If you have no copy here, download [the saved 3.3 project](https://easydiffraction.org/assets/lessons/lbco_hrpt_fitted.zip) and extract its folder. For Python or the command line, put the folder beside this notebook or in a new working directory for this lesson. In this lesson you compare a fit with the tie and one with both displacements free.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the fitted LBCO project from lesson 3.3, then fit a copy without the La/Ba tie. Correlations come from a fit, so this fit with Ba B iso free gives the table the next steps read. It uses 16 free parameters and ends at reduced χ² 1.30 and Rwp 7.23 %.

# %%
project = edi.Project.load('lbco_hrpt_fitted')
project.save_as('lbco_correlations')
structure = project.structures['lbco']
la = structure.atom_sites['La'].adp_iso
ba = structure.atom_sites['Ba'].adp_iso
# Remove the tie from the fitted copy and free Ba.
project.analysis.constraints.clear()
project.analysis.aliases.clear()
ba.free = True
result = project.analysis.fit()
free_before, chi2_before = len(result.values), result.reduced_chi_square
assert result.success and free_before == 16 and abs(chi2_before - 1.30) < 0.02
assert la.uncertainty > 10 and ba.uncertainty > 10

# %% [markdown]
# <a id="step-02"></a>2. Find the La/Ba correlation. The La/Ba cell rounds to −1.00, indicating a strong anticorrelation. The calculated pattern changes very little when one value rises and the other falls. Check the uncertainties in the next step. The notebook chart needs a network connection and a front end that shows HTML, such as JupyterLab.

# %%
project.display.fit.correlations()
pair = {'lbco.atom_site.La.adp_iso', 'lbco.atom_site.Ba.adp_iso'}
for item in result.correlations:
    if {item.parameter_unique_name_i, item.parameter_unique_name_j} == pair:
        print(f'La/Ba correlation: {item.correlation:.2f}')

# %% [markdown]
# <a id="step-03"></a>3. Read the two standard uncertainties. The untied fit ends at reduced χ² 1.30, with both standard uncertainties far larger than 10 Å². Their exact values are sensitive to small changes in the starting point. The saved model rounds the displacements to their large uncertainties. Use the values in `untied-fit.txt` from before rounding to start the tied fit on the command line.

# %%
print(f'La: {la.value:.2f} ± {la.uncertainty:.2f} Å²')
print(f'Ba: {ba.value:.2f} ± {ba.uncertainty:.2f} Å²')
la_su_before = la.uncertainty

# %% [markdown]
# <a id="step-04"></a>4. Fix the Ba displacement. Fixing Ba holds it at its present value. The equation of the next step is a different operation: it sets Ba from La at every fit iteration. The CLI first restores both B iso values from the fit output because the saved project rounded them to their large uncertainties.

# %%
ba.free = False

# %% [markdown]
# <a id="step-05"></a>5. Apply the biso_Ba = biso_La equation using 2.5. Ba B iso now follows La B iso, so the pair counts as one free parameter.

# %%
project.analysis.aliases.create(id='biso_La', param=la)
project.analysis.aliases.create(id='biso_Ba', param=ba)
project.analysis.constraints.create(id='biso_Ba', expression='biso_Ba = biso_La')
project.display.constraints()

# %% [markdown]
# <a id="step-06"></a>6. Refit. The App and Python retain the untied fit in memory. The CLI starts from its saved project with La and Ba B iso restored from the untied fit output. In each interface reduced χ² starts and ends at about 1.30, with 15 free parameters.

# %%
def read_tie_start(preamble):
    print(f'Tied start, reduced χ²: {preamble.pre_fit.reduced_chi_square:.6f}')

result = project.analysis.fit(on_start=read_tie_start)
print(f'Tied end, reduced χ²: {result.reduced_chi_square:.6f}')
project.display.fit.results()

# %% [markdown]
# <a id="step-07"></a>7. Check that the La/Ba pair has left the correlations. Ba B iso is no longer free, so the table of free-parameter correlations has no La/Ba entry. This says nothing about the physics: the two are now one parameter.

# %%
project.display.fit.correlations()
print('La/Ba pair present:', any(
    {item.parameter_unique_name_i, item.parameter_unique_name_j} == pair
    for item in result.correlations
))

# %% [markdown]
# <a id="step-08"></a>8. Compare the two fits. With the tie in place, the fit has 15 free parameters instead of 16. Both fits end at reduced χ² 1.30. On the CLI, compare the live fit outputs in `untied-fit.txt` and `tied-fit.txt`. The La s.u. falls from more than 10 Å² to 0.028 Å².

# %%
print(f'Free parameters: {free_before} before the tie, {len(result.values)} after')
print(f'Reduced χ²: {chi2_before:.2f} before the tie, {result.reduced_chi_square:.2f} after')
print(f'La s.u.: {la_su_before:.2f} Å² before the tie, {la.uncertainty:.3f} Å² after')
assert result.success and len(result.values) == 15
assert abs(result.reduced_chi_square - chi2_before) < 0.02
assert abs(la.uncertainty - 0.028) < 0.005

# %% [markdown]
# ## Result
#
# - Before the tie: 16 free parameters, reduced χ² 1.30, La/Ba correlation rounding to −1.00 and both B iso uncertainties above 10 Å². Read the unrounded values in the fit before inspecting the rounded project file.
# - After the tie: 15 free parameters, reduced χ² 1.30, no La/Ba correlation, La B iso 0.515 ± 0.028 Å². The saved files give `La La 0 0 0 a 1 0.5 0.515(28) Biso`, `Ba Ba 0 0 0 a 1 0.5 0.515 Biso`, `_fit_result.reduced_chi_square 1.29685` and `_fit_result.n_free_parameters 15`. Ba follows La and inherits its s.u. when the project is reopened.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
