"""5.7. Fit by symmetry modes."""
# %% [markdown]
# # 5.7. Fit by symmetry modes
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.7/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.7/)
#
# **Before this** [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/), [6.3. Several detector banks](https://easydiffraction.org/python/tutorials/lessons/6.3/)
#
# ## What you will learn
#
# - Read a structure described by symmetry modes of a parent group.
# - Fit magnetic and displacive mode amplitudes, and compare them with published values.

# %% [markdown]
# ## Starting state
#
# Use FullProf's Ho₂BaCuO₅ example on WISH at 1.5 K, four bank pairs, with FullProf's free parameters.
#
# - Case `pd-neut-tof_ho2bacuo5-wish`: `analysis/analysis.edi`, `experiments/wish.edi`, `project.edi`, `structures/Ho2BaCuO5.edi`, `structures/Ho2O3.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Ho₂BaCuO₅ example. The project holds two structures, Ho2BaCuO5 and the small impurity phase Ho2O3, and one WISH experiment with four bank datasets: wish_5_6, wish_4_7, wish_3_8 and wish_2_9, one for each pair of detector banks.

# %%
path = edi.download_data('pd-neut-tof_ho2bacuo5-wish', destination='data')
project = edi.Project.load(path)
print(project.structures.names)
print([bank.name for bank in project.experiments['wish'].banks])

# %% [markdown]
# <a id="step-02"></a>2. Inspect the magnetic symmetry modes. The magnetic group is P2₁'/c (BNS). The moments are described by 18 magnetic modes of the parent group Pnma, from the irreps mY1, mGM4- and mGM3-. The mGM3- amplitudes stay at zero. Each amplitude is in μB, and the site moments follow from the amplitudes. Mode 2, the second mY1 mode, starts at 14.21 μB.

# %%
project.display.structure('Ho2BaCuO5')

# %% [markdown]
# <a id="step-03"></a>3. Inspect the displacive modes. The atom coordinates follow from 54 displacive mode amplitudes, in Å. The free set is FullProf's: 248 free parameters, with the mode amplitudes and, for each bank pair, the scales, extinction, special reflections, peak shape and background. Four magnetic amplitudes stay at 0, as FullProf holds them.

# %%
project.display.parameters.free()

# %% [markdown]
# <a id="step-04"></a>4. Run the joint fit. The four patterns are fitted together with 248 free parameters. The fit starts a little away from FullProf's minimum and ends with reduced χ² about 22.93 and Rwp about 3.16 %.

# %%
result = project.analysis.fit()
print(f"{len(result.values)} free parameters, reduced χ² {result.reduced_chi_square:.2f}")
# The results show in a notebook front end that renders HTML, such as JupyterLab or VS Code.
project.display.fit.results()

# %% [markdown]
# <a id="step-05"></a>5. Compare a fitted amplitude with FullProf's. Mode 2 is about 14.23 μB after the fit. FullProf's value, converted to the same convention, is 14.21 μB with an s.u. of 0.85 μB. Every refined magnetic amplitude stays within FullProf's s.u. of FullProf's value. The case's PROVENANCE.md lists all of them.

# %%
project.display.structure('Ho2BaCuO5')

# %% [markdown]
# ## Result
#
# - The fit uses 13,426 points of four patterns and 248 free parameters. It ends with reduced χ² about 22.93 and Rwp about 3.16 %.
# - The amplitude of magnetic mode 2 is about 14.23 μB, against FullProf's 14.21 μB with an s.u. of 0.85 μB.
# - On the command line, `hbco/structures/Ho2BaCuO5.edi` holds the mode amplitudes; `hbco/analysis/analysis.edi` holds `_fit_result.reduced_chi_square`.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.8. Fit CeB₆ with two propagation vectors](https://easydiffraction.org/python/tutorials/lessons/5.8/)
