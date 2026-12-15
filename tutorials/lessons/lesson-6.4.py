"""6.4. Shared parameters."""
# %% [markdown]
# # 6.4. Shared parameters
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.4/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.4/)
#
# **Before this** [2.5. Your own ties and equations](https://easydiffraction.org/python/tutorials/lessons/2.5/), [4.3. Time-of-flight single crystal](https://easydiffraction.org/python/tutorials/lessons/4.3/), [6.2. Joint fit of neutron and X-ray data](https://easydiffraction.org/python/tutorials/lessons/6.2/)
#
# ## What you will learn
#
# - Share compatible parameters across banks.
# - Compare sharing with the alias and constraint rows that tie the same parameters by hand.

# %% [markdown]
# ## Starting state
#
# Use the SENJU catalogue case, whose three extinction coefficients are shared across its six banks. Step 8 builds the same ties by hand, with aliases and constraints, and fits them for comparison.
#
# - Case `sc-neut-tof_taurine-senju`: `analysis/analysis.edi`, `experiments/senju.edi`, `project.edi`, `structures/taurine.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the SENJU example. Use a source build for the Python notebook. In a checkout of the [EasyDiffraction source](https://github.com/enhantica/edi) that includes the public Parameter.shared property, run `pixi run core-build`. Start JupyterLab with `pixi run jupyter lab` from that checkout and use its Python kernel.

# %%
if not hasattr(edi.Parameter, "shared"):
    raise RuntimeError('Use an EasyDiffraction build with the public Parameter.shared property. See the setup instructions above.')

path = edi.download_data('sc-neut-tof_taurine-senju', destination='data')
project = edi.Project.load(path)
print(project.experiments.names)
# The shared extinction coefficients: one value each for all six banks
extinction = project.experiments['senju'].banks[0].extinction
print('coefficient_11', 'shared' if extinction.coefficient_11.shared else 'not shared')
print('coefficient_22', 'shared' if extinction.coefficient_22.shared else 'not shared')
print('coefficient_33', 'shared' if extinction.coefficient_33.shared else 'not shared')

# %% [markdown]
# <a id="step-02"></a>2. Select a shared extinction coefficient. In the app you choose **x11** in the table. Python and the command line read the extinction fields of bank 1: **x11** is `coefficient_11`, the one the next step edits.

# %%
# x11 (coefficient_11), x22 and x33 of bank 1; the next step edits x11
print('coefficient_11', extinction.coefficient_11)
print('coefficient_22', extinction.coefficient_22)
print('coefficient_33', extinction.coefficient_33)

# %% [markdown]
# <a id="step-03"></a>3. Clear and tick its Shared box again. This step only edits the list of shared parameters and puts it back as it was; the fit at step 6 uses the shared list as it comes.

# %%
x11 = extinction.coefficient_11
# Clear Shared: each bank has its own x11 again
x11.shared = False
print('x11 shared after clearing:', x11.shared)
# Tick it again: banks 2 to 6 use bank 1's x11 once more
x11.shared = True
print('x11 shared after ticking:', x11.shared)

# %% [markdown]
# <a id="step-04"></a>4. Inspect the empty aliases.

# %%
# Sharing needs no aliases
print('aliases:', len(project.analysis.aliases))

# %% [markdown]
# <a id="step-05"></a>5. Inspect the empty constraints.

# %%
# and no constraints either
print('constraints:', len(project.analysis.constraints))

# %% [markdown]
# <a id="step-06"></a>6. Run the joint fit. The fit uses 947 of the 1540 reflections above the 3σ threshold, and its reduced χ² is about 30.27. Read it from the fit summary: the `_fit_result` rows saved in `analysis.edi` count all 1540 reflections and show a reduced χ² of about 14704.8. The CLI keeps the fit-time statistics in `shared-fit.txt`.

# %%
result = project.analysis.fit()
# The results view is HTML that loads a library from the internet. Open the notebook
# in Jupyter or VS Code with an internet connection to see it.
project.display.fit.results()
print('reduced χ²', round(result.reduced_chi_square, 2))

# %% [markdown]
# <a id="step-07"></a>7. Compare the three shared coefficients across all six banks. Each bank has x11 about 0.0584, x22 about 0.0139 and x33 about 0.0076. Use a tolerance of 0.0001 for comparing the coefficients between the two fits.

# %%
def extinction_values(project):
    by_bank = {}
    for bank in project.experiments['senju'].banks:
        extinction = bank.extinction
        by_bank[bank.name] = (
            extinction.coefficient_11.value,
            extinction.coefficient_22.value,
            extinction.coefficient_33.value,
        )
    return by_bank

shared_values = extinction_values(project)
for bank, values in shared_values.items():
    print(bank, *(f'{value:.4f}' for value in values))

# %% [markdown]
# <a id="step-08"></a>8. Compare it with the earlier manual-tie fit. The manual-tie form has no shared rows: one alias for each bank's coefficient and one constraint for each of banks 2 to 6, such as `x11_2 = x11_1`. Both forms fit to the same x11, 0.0584(36), and the same reduced χ², 30.27. Compare all three coefficients in all six banks. Read each reduced χ² from its fit-time summary.

# %%
# Build the manual-tie form from a fresh copy of the start
ties = edi.Project.load(path)
banks = [bank.extinction for bank in ties.experiments['senju'].banks]

def tie_coefficients(label, parameters):
    for bank, parameter in enumerate(parameters, start=1):
        parameter.shared = False
        alias = f'x{label}_{bank}'
        ties.analysis.aliases.create(id=alias, param=parameter)
        if bank > 1:
            # Banks 2 to 6 get their value from bank 1.
            parameter.free = False
            ties.analysis.constraints.create(id=alias, expression=f'{alias} = x{label}_1')

tie_coefficients('11', [bank.coefficient_11 for bank in banks])
tie_coefficients('22', [bank.coefficient_22 for bank in banks])
tie_coefficients('33', [bank.coefficient_33 for bank in banks])
print('aliases:', len(ties.analysis.aliases), 'constraints:', len(ties.analysis.constraints))
# The first two alias rows: alias, then the parameter it names
for alias in list(ties.analysis.aliases)[:2]:
    print(alias.id, alias.parameter_unique_name)
# The first constraint row: bank 2's x11 takes bank 1's value
constraint = list(ties.analysis.constraints)[0]
print(constraint.id, constraint.expression)
tied = ties.analysis.fit()
manual_values = extinction_values(ties)
for bank, values in manual_values.items():
    print(bank, *(f'{value:.4f}' for value in values))
if manual_values.keys() != shared_values.keys() or any(
    abs(a - b) > 0.0001
    for bank, values in shared_values.items()
    for a, b in zip(values, manual_values[bank], strict=True)
):
    raise ValueError('The manual and shared extinction coefficients differ.')
print(f'Shared χ²: {result.reduced_chi_square:.2f}, manual ties χ²: {tied.reduced_chi_square:.2f}')

# %% [markdown]
# <a id="step-09"></a>9. Check a Shared scale against a hand-written constraint. Both fits start from the same unedited SENJU project. Keep the three extinction coefficients shared in both copies. In the first copy, share the scale of the linked taurine structure across the banks. In the second, give the six scales aliases and constrain banks 2 to 6 to bank 1. Compare their fit-time reduced χ² within 0.000001 and the six fitted scales within 0.00001.

# %%
from math import isclose

banks = [f'senju_{number}' for number in range(1, 7)]

def scales(project):
    return [project.experiments[bank].linked_structures['taurine'].scale for bank in banks]

shared = edi.Project.load(path)
shared_scales = scales(shared)
shared_scales[0].shared = True

manual = edi.Project.load(path)
manual_scales = scales(manual)
for number, scale in enumerate(manual_scales, 1):
    alias = f'scale_{number}'
    manual.analysis.aliases.create(id=alias, param=scale)
    if number > 1:
        scale.free = False
        manual.analysis.constraints.create(id=alias, expression=f'{alias} = scale_1')

shared_fit = shared.analysis.fit()
manual_fit = manual.analysis.fit()
if not (shared_fit.converged and manual_fit.converged):
    raise ValueError('Both scale fits must converge.')
if not isclose(shared_fit.reduced_chi_square, manual_fit.reduced_chi_square, abs_tol=0.000001, rel_tol=0):
    raise ValueError('The scale fits give different reduced χ².')
reference = shared_scales[0].value
if not all(isclose(scale.value, reference, abs_tol=0.00001, rel_tol=0)
           for scale in [*shared_scales, *manual_scales]):
    raise ValueError('The fitted scales differ across the banks or the projects.')
print(f'Reduced χ²: {shared_fit.reduced_chi_square:.5f}; shared scale: {reference:.5f}')


# %% [markdown]
# ## Result
#
# - The shared fit and the manual-tie fit give the same result: x11 0.0584(36) in every bank and reduced χ² 30.27 over 947 reflections.
# - All three extinction coefficients match between the shared and manual fits in all six banks within 0.0001.
# - The scale comparison gives reduced χ² about 44.46348 in both copies and a common scale of about 3.126.
# - On the CLI, compare the fit-time statistics in `shared-fit.txt` and `manual-fit.txt`.
# - Read the reduced χ² from the fit summary. The saved `_fit_result` rows count all 1540 reflections and show about 14704.8.

# %% [markdown]
# ## Next
#
# [6.5. Sequential fits](https://easydiffraction.org/python/tutorials/lessons/6.5/)
