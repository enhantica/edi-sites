"""5.6. Fit a magnetic single crystal."""
# %% [markdown]
# # 5.6. Fit a magnetic single crystal
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.6/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.6/)
#
# **Before this** [4.2. Your first single-crystal fit](https://easydiffraction.org/python/tutorials/lessons/4.2/), [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/)
#
# ## What you will learn
#
# - Fit one crystal at three temperatures independently.
# - Identify a reflection whose intensity comes from magnetic order.
# - Compare the refined cobalt moments with published single-crystal results.

# %% [markdown]
# ## Starting state
#
# Use the unfitted HEiDi project at 2.5 K, 55 K and 300 K. All three datasets use the same starting model for the atomic arrangement, with temperature-specific cell and site values. Only the 2.5 K model has magnetic moments, which start at zero. In Python and the command line, start in a new empty folder.
#
# - Case `sc-neut-cwl_cosio-heidi`: `project.edi`, `analysis/analysis.edi`, `experiments/heidi_2k5.edi`, `experiments/heidi_55k.edi`, `experiments/heidi_300k.edi`, `structures/cosio_2k5.edi`, `structures/cosio_55k.edi`, `structures/cosio_300k.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Co₂SiO₄ HEiDi project. The three neutron datasets were measured on the same crystal at a wavelength of 0.552 Å. The example provides the atomic positions and the reflections for each temperature.

# %%
path = edi.download_data('sc-neut-cwl_cosio-heidi', destination='data')
project = edi.Project.load(path)
print([experiment.name for experiment in project.experiments])


# %% [markdown]
# <a id="step-02"></a>2. Check which structure each dataset fits. The common starting model uses space group Pnma for the atomic arrangement. Each experiment links to its own temperature-specific structure and has its own starting scale of 10. The 2.5 K structure includes magnetic group 62.441 (Pnma.1), with k = 0, so its magnetic order repeats with the same translations as the atomic structure. See lesson 5.1 for reading the magnetic group and k.

# %%
for experiment in project.experiments:
    for link in experiment.linked_structures:
        print(experiment.name, link.structure_id, 'scale', link.scale.value)
low_temperature = project.structures['cosio_2k5']
group = low_temperature.space_group_magn
print(group['number_bns'], group['name_bns'])


# %% [markdown]
# <a id="step-03"></a>3. Inspect the reflections at 2.5 K. Read the indices and F² on the dataset’s intensity scale as in lesson 4.1. The atomic arrangement in Pnma forbids reflection 1 0 0. Its measured F² of 130.81 is evidence of magnetic order. The zero-moment start calculates F² = 0 for this row. The same applies to 1 1 0 and 0 0 1. The case estimates the standard uncertainties at 2.5 K from the higher-temperature data and from comparable reflections. The fitted moment uncertainties depend on those estimates.

# %%
from math import tau

experiment = project.experiments['heidi_2k5']
project.analysis.calculate()

def print_reflections(experiment):
    """Show the first four reflections and their intensity misfits."""
    reflections = experiment.refln
    print('h k l  Q (Å⁻¹)  F² measured  F² calculated  Δ / s.u.')
    for row in range(4):
        q = 2 * tau * reflections.sin_theta_over_lambda[row]
        measured = reflections.intensity_meas[row]
        calculated = reflections.intensity_calc[row]
        misfit = (measured - calculated) / reflections.intensity_meas_su[row]
        print(reflections.index_h[row], reflections.index_k[row], reflections.index_l[row],
              f'{q:8.3f} {measured:12.2f} {calculated:14.2f} {misfit:8.2f}')

print_reflections(experiment)


# %% [markdown]
# <a id="step-04"></a>4. Check the independent fitting mode. The project fits each dataset from its own initial parameter values. It never uses the fitted values from another temperature. No parameter is shared between temperatures. Only the 2.5 K model fits moments. Co1 frees Mx, My and Mz. The group symmetry allows only My on Co2.

# %%
print(project.analysis.fitting_mode, len(project.free_parameters), 'free parameters')
for moment in low_temperature.atom_site_moment:
    print(moment.id, moment.symmform, moment.crystalaxis_x,
          moment.crystalaxis_y, moment.crystalaxis_z)


# %% [markdown]
# <a id="step-05"></a>5. Fit all three datasets. This runs three fits. The CLI logs each fit separately and saves the fitted values to `cosio`. The pooled result combines agreement across the three datasets. Check for Success and pooled reduced χ² about 0.62, with weighted R(F²), or wR(F²), about 4.18%.

# %%
result = project.analysis.fit()
if not result.success:
    raise RuntimeError(result.status)
if not (abs(result.reduced_chi_square - 0.619) <= 0.001 and abs(result.rwp - 0.0418) <= 0.0001):
    raise ValueError('The pooled fit is outside the expected agreement.')
print(f'Pooled reduced χ² {result.reduced_chi_square:.3f}')
print(f'Pooled wR(F²) {result.rwp:.2%}')


# %% [markdown]
# <a id="step-06"></a>6. Compare agreement across the three temperatures. At 2.5 K there are 1,424 reflections and 50 free parameters, at 55 K there are 1,465 and 46, and at 300 K there are 1,624 and 46. The separate reduced χ² values are about 0.61, 0.76 and 0.50, respectively. The wR(F²) values are about 3.77%, 3.79% and 6.15%. Reduced χ² sums squared differences in units of their standard uncertainties and divides by the degrees of freedom. The 2.5 K uncertainties are estimates, so interpret the reduced χ² and moment uncertainties with that limitation.

# %%
bank_by_name = {bank.name: bank for bank in result.banks}
references = (
    (2.5, 'heidi_2k5', 1424, 50, 0.61, 0.0377),
    (55, 'heidi_55k', 1465, 46, 0.76, 0.0379),
    (300, 'heidi_300k', 1624, 46, 0.50, 0.0615),
)
assigned = set()
print('Temperature (K)  Reflections  Free  Reduced χ²  wR(F²)')
for temperature, name, points, expected_free, chi_ref, wr_ref in references:
    bank = bank_by_name[name]
    # An independent fit varies parameters of this experiment and its linked structure.
    links = project.experiments[name].linked_structures
    prefixes = (f'experiments[{name}].', *(f'structures[{link.structure_id}].' for link in links))
    fitted = {path for path in result.values if path.startswith(prefixes)}
    free = len(fitted)
    if bank.n_points != points or free != expected_free or fitted & assigned:
        raise ValueError(f'{name}: expected {points} reflections and {expected_free} distinct free parameters.')
    assigned.update(fitted)
    reduced_chi_square = bank.chi_square / (bank.n_points - free)
    if not (abs(reduced_chi_square - chi_ref) <= 0.01 and abs(bank.rwp - wr_ref) <= 0.0001):
        raise ValueError(f'{name}: fit agreement outside the expected range.')
    print(f'{temperature:15g} {bank.n_points:12d} {free:5d} {reduced_chi_square:11.2f} {bank.rwp:7.2%}')
if assigned != set(result.values) or len(bank_by_name) != len(references):
    raise ValueError('Expected every fitted parameter to belong to one of the three datasets.')


# %% [markdown]
# <a id="step-07"></a>7. Read the fitted 2.5 K reflections along Q. The Pattern view shows measured minus calculated F or F². The notebook and CLI use F². At Q about 0.611 Å⁻¹ (sin θ/λ about 0.0486 Å⁻¹), 1 0 0 now has calculated F² about 134.2 against measured 130.81. Its difference changes from about +19 to −0.49 standard uncertainties. Reflection 0 0 1, at Q about 1.315 Å⁻¹, still has a difference of about −3.28 standard uncertainties. Convergence leaves individual misfits.

# %%
print_reflections(experiment)
reflections = experiment.refln
indices = zip(reflections.index_h, reflections.index_k, reflections.index_l, strict=True)
row = next(i for i, hkl in enumerate(indices) if hkl == (1, 0, 0))
if not (abs(reflections.intensity_meas[row] - 130.81) <= 0.01
        and abs(reflections.intensity_calc[row] - 134.2) <= 0.1):
    raise ValueError('Reflection 1 0 0 is outside the expected F² range.')


# %% [markdown]
# <a id="step-08"></a>8. Inspect the overall agreement of measured and calculated intensities. In Meas vs calc, the horizontal axis is calculated and the vertical axis is measured. The App uses F or F², as named on the axes. The notebook and report below use F². Points near the diagonal agree. Use Pattern from step 7 to locate individual misfits by Q. In the CLI, open `cosio-report.html` and find the chart for `heidi_2k5`. In JupyterLab or VS Code, install Plotly with `python -m pip install plotly` if needed before drawing the scatter plot below.

# %%
import plotly.graph_objects as go

reflections = experiment.refln
measured = reflections.intensity_meas
calculated = reflections.intensity_calc
low = min(min(measured), min(calculated))
high = max(max(measured), max(calculated))
figure = go.Figure(go.Scatter(x=calculated, y=measured, mode='markers', name='2.5 K reflections'))
figure.add_scatter(x=[low, high], y=[low, high], mode='lines', name='Equal F²')
figure.update_layout(xaxis_title='Calculated F²', yaxis_title='Measured F²')
figure.show()


# %% [markdown]
# <a id="step-09"></a>9. Compare the 2.5 K cobalt moments with the published values. Co1 fits to (1.198(48), 3.553(43), 0.75(14)) μB and Co2 to (0, 3.313(45), 0) μB. The parentheses give the standard uncertainty in the last digits. At 2.5 K, the standard uncertainties of the measured intensities are estimated from higher-temperature data. The standard uncertainties of the fitted moments depend on those estimates. Table 4 gives (1.20(3), 3.64(2), 0.57(9)) μB and (0, 3.35(2), 0) μB. Dividing each difference by the two uncertainties added in quadrature gives a comparison of scale. The largest is about 1.84, for Co1 My. Both fits use data from the same crystal, so the results can be correlated. [Sazonov et al., Acta Cryst. B 65 (2009), Table 4](https://doi.org/10.1107/S0108768109042499).

# %%
from math import isclose

expected = {'Co1': (1.198, 3.553, 0.75), 'Co2': (0, 3.313, 0)}
limits = {'Co1': (0.001, 0.001, 0.01), 'Co2': (0, 0.001, 0)}
for site, values in expected.items():
    moment = low_temperature.atom_site_moment[site]
    fitted = (moment.crystalaxis_x.value, moment.crystalaxis_y.value, moment.crystalaxis_z.value)
    if not all(isclose(v, ref, rel_tol=0, abs_tol=tol)
               for v, ref, tol in zip(fitted, values, limits[site], strict=True)):
        raise ValueError(f'{site}: the fitted moment is outside the expected range.')
    print(site, moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z)


# %% [markdown]
# ## Result
#
# - The three fits use 4,513 reflections and 142 free parameters in total. The pooled reduced χ² is about 0.619 and pooled wR(F²) is about 4.18%.
# - At 2.5 K, 55 K and 300 K, the three fits give reduced χ² about 0.61, 0.76 and 0.50, respectively.
# - At 2.5 K, reflection 1 0 0 has measured F² 130.81 and calculated F² about 134.2. The fit gives Co1 (1.198(48), 3.553(43), 0.75(14)) μB and Co2 My 3.313(45) μB, within about two combined standard uncertainties of Table 4.
# - Whole-number counts match exactly. Compare fitted values and fit statistics to within 1 in the last digit shown. The command line saves the fit summary in `cosio/analysis/analysis.edi` and the moments in `cosio/structures/cosio_2k5.edi`.

# %% [markdown]
# ## Next
#
# [5.7. Fit by symmetry modes](https://easydiffraction.org/python/tutorials/lessons/5.7/)
