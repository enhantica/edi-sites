"""6.3. Several detector banks."""
# %% [markdown]
# # 6.3. Several detector banks
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.3/)
#
# **Before this** [3.8. Time-of-flight data](https://easydiffraction.org/python/tutorials/lessons/3.8/), [3.9. Calibrate with a standard](https://easydiffraction.org/python/tutorials/lessons/3.9/), [6.2. Joint fit of neutron and X-ray data](https://easydiffraction.org/python/tutorials/lessons/6.2/)
#
# ## What you will learn
#
# - Fit multiple banks with one structure.
# - Keep calibration and scale per bank.

# %% [markdown]
# ## Starting state
#
# Use the five-bank WISH catalogue start with all experiment blocks.
#
# - Case `pd-neut-tof_ncaf-wish`: `analysis/analysis.edi`, `experiments/wish.edi`, `project.edi`, `structures/ncaf.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied WISH project.

# %%
path = edi.download_data('pd-neut-tof_ncaf-wish', destination='data')
project = edi.Project.load(path)
# One structure and one WISH experiment with five bank datasets
print(project.structures.names)
print(project.experiments.names)
wish = project.experiments['wish']
banks = {bank.name: bank for bank in wish.banks}

# %% [markdown]
# <a id="step-02"></a>2. Select one pair of banks. Each dataset holds one pair of banks at the same angle: **wish_1_10** holds banks 1 and 10, at 2θ 27.081°.

# %%
instrument = banks['wish_1_10'].instrument
# Banks 1 and 10 sit at this angle
print('wish_1_10 at 2θ', instrument.setup_twotheta_bank.value, '°')

# %% [markdown]
# <a id="step-03"></a>3. Inspect its calibration coefficients.

# %%
# The time-of-flight calibration of wish_1_10: TOF linear about 4985 µs/Å,
# with the offset in µs and the quadratic term
print('calib_d_to_tof_offset', instrument.calib_d_to_tof_offset)
print('calib_d_to_tof_linear', instrument.calib_d_to_tof_linear)
print('calib_d_to_tof_quadratic', instrument.calib_d_to_tof_quadratic)

# %% [markdown]
# <a id="step-04"></a>4. Select another pair of banks.

# %%
instrument = banks['wish_2_9'].instrument
# Banks 2 and 9 sit at a larger angle
print('wish_2_9 at 2θ', instrument.setup_twotheta_bank.value, '°')

# %% [markdown]
# <a id="step-05"></a>5. Inspect its coefficients.

# %%
# TOF linear of wish_2_9 is about 10390 µs/Å, about twice that of wish_1_10
print('calib_d_to_tof_offset', instrument.calib_d_to_tof_offset)
print('calib_d_to_tof_linear', instrument.calib_d_to_tof_linear)
print('calib_d_to_tof_quadratic', instrument.calib_d_to_tof_quadratic)

# %% [markdown]
# <a id="step-06"></a>6. Run the prepared joint fit. Rwp of all the banks together is about 7.69 %. Each pair of banks has its own Rwp, between about 4.65 % and 8.28 %.

# %%
# Keep each pair's TOF linear before the fit, to compare at the next step
before = {e.name: e.instrument.calib_d_to_tof_linear.value for e in wish.banks}
# and each pair's own scale of ncaf, 40 for every pair at the start
before_scale = {e.name: e.linked_structures['ncaf'].scale.value for e in wish.banks}
result = project.analysis.fit()
# The results view is HTML that loads a library from the internet. Open the notebook
# in Jupyter or VS Code with an internet connection to see it.
project.display.fit.results()
# Rwp of each pair of banks, then of all the banks together
for bank in result.banks:
    print(bank.name, bank.n_points, 'points, Rwp', round(bank.rwp * 100, 2), '%')
print('all banks: Rwp', round(result.rwp * 100, 2), '%')

# %% [markdown]
# <a id="step-07"></a>7. Compare the two sets of saved coefficients. Each pair keeps its own TOF linear and its own scale: the fit moves each one from its value before the fit. The scale of **ncaf** starts at 40 for every pair and ends at about 37.07 for **wish_1_10** and 36.18 for **wish_2_9**.

# %%
# TOF linear in µs/Å before and after the fit: each pair keeps its own value
for name in ('wish_2_9', 'wish_1_10'):
    linear = banks[name].instrument.calib_d_to_tof_linear
    print(name, 'before', before[name], 'after', linear)
# The scale of ncaf for each pair, before and after the fit
for name in ('wish_2_9', 'wish_1_10'):
    scale = banks[name].linked_structures['ncaf'].scale
    print(name, 'scale before', before_scale[name], 'after', scale)

# %% [markdown]
# ## Result
#
# - Check the separate fitted TOF linear of the two pairs of banks, in µs/Å, their separate scales, and the Rwp of all the banks together.
# - `_instrument.calib_d_to_tof_linear 4985.29(89)` from saved `data_wish_1_10` in `wish/experiments/wish.edi`.
# - `_instrument.calib_d_to_tof_linear 10389.80(83)` from saved `data_wish_2_9` in `wish/experiments/wish.edi`.
# - `ncaf 37.07(35) 1.0` and `ncaf 36.18(40) 1.0` from saved `data_wish_1_10` in `wish/experiments/wish.edi` and `data_wish_2_9` in `wish/experiments/wish.edi`: each pair's own scale, both 40 before the fit.
# - `_fit_result.prof_wr_factor 0.0769537` from saved `wish/analysis/analysis.edi`: Rwp about 7.69 %. Python prints the same 7.69 % straight after the fit.

# %% [markdown]
# ## Next
#
# [6.4. Shared parameters](https://easydiffraction.org/python/tutorials/lessons/6.4/)
