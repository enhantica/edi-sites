"""5.4. Compare candidates."""
# %% [markdown]
# # 5.4. Compare candidates
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.4/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.4/)
#
# **Before this** [5.3. Choose a magnetic group](https://easydiffraction.org/python/tutorials/lessons/5.3/), [3.4. Fit quality and the report](https://easydiffraction.org/python/tutorials/lessons/3.4/)
#
# ## What you will learn
#
# - Fit two candidate magnetic groups, the second started from the fitted first.
# - Compare their fit statistics, residuals and moments, and choose one.

# %% [markdown]
# ## Starting state
#
# Candidate A is the D20 example at 2.3 K, in group 62.441. Candidate B is the fitted candidate A with its group changed to 62.448. Both fits use the same data and 31 free parameters, with the automatic background held fixed. A starts from the example and B starts from the values A fitted.
#
# - Case `pd-neut-cwl_cosio-d20_2k`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`
# - Case `pd-neut-cwl_cosio-d20`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open candidate A. Candidate A is magnetic group 62.441, Pnma.1, with k = 0.

# %%
import math

path = edi.download_data('pd-neut-cwl_cosio-d20_2k', destination='data')
project_a = edi.Project.load(path)
print(project_a.structures['cosio'].space_group_magn['number_bns'])

# %% [markdown]
# <a id="step-02"></a>2. Fit candidate A. The fit starts at reduced χ² 36.23 and ends at 6.69. Candidate A gives Co1 (0.934, 2.929, −0.04) μB, 3.07 μB in size, and Co2 My 2.540(39) μB.

# %%
result_a = project_a.analysis.fit()
# The results show in a notebook front end that renders HTML, such as JupyterLab or VS Code.
# Its charts load their libraries from the web, so they need an internet connection.
project_a.display.fit.results()
def print_moments(project):
    """Each Co site's moment components in μB, its symmetry form and its size |M|."""
    for moment in project.structures['cosio'].atom_site_moment:
        values = moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z
        size = math.sqrt(sum(value.value**2 for value in values))
        print('  ', moment.id, *values, moment.symmform, f'|M| = {size:.2f} μB')


print_moments(project_a)

# %% [markdown]
# <a id="step-03"></a>3. Save candidate A. Candidate B starts from the saved copy of A. Both fits use the same measured pattern and free the same kinds of parameters. The scale, profile and cell values were optimized for A. The comparison tests B from this particular start.

# %%
project_a.save_as('cosio_candidate_a')

# %% [markdown]
# <a id="step-04"></a>4. Open candidate B. Candidate B is the fitted candidate A with its group changed to 62.448, Pn'ma'. It keeps the values A fitted and the same 31 free parameters. On the command line, change the group in a copy of candidate A: its number, and the time reversal (-1) of the 4 operations that move an atom by half a cell along a.

# %%
project_b = edi.Project.load('cosio_candidate_a')
project_b.structures['cosio'].set_magnetic_space_group('62.448')
print(project_b.structures['cosio'].space_group_magn['name_uni'], len(project_b.free_parameters), 'free')

# %% [markdown]
# <a id="step-05"></a>5. Fit candidate B. The fit starts from the values candidate A fitted, at reduced χ² 116.30, and ends at 62.85. Candidate B gives Co1 (−0.18, 0.43, −1.48) μB, 1.54 μB in size, and Co2 My −0.67(34) μB.

# %%
result_b = project_b.analysis.fit()
project_b.display.fit.results()
print_moments(project_b)

# %% [markdown]
# <a id="step-06"></a>6. Save candidate B. On the command line, the fit has already saved candidate B in `cosio_candidate_b`.

# %%
project_b.save_as('cosio_candidate_b')

# %% [markdown]
# <a id="step-07"></a>7. Compare the same residual region. From 2θ 10 to 40°, candidate A's residual runs from −140 to +175 counts, largest at the first magnetic peak near 10.8°. Candidate B's runs from −151 to +1502 counts, with large spikes at the magnetic peaks. In Python the first chart is candidate A and the second candidate B. On the command line a calculation first writes each candidate's calculated pattern into its experiment file.

# %%
# The low-angle region, where the purely magnetic peaks are
def residual_range(project):
    """The smallest and largest measured minus calculated intensity from 2θ 10 to 40°, in counts."""
    data = project.experiments['d20'].data
    rows = [row for row in range(len(data.two_theta)) if 10 <= data.two_theta[row] <= 40]
    residual = [data.intensity_meas[row] - data.intensity_calc[row] for row in rows]
    return min(residual), max(residual)


for label, project in (('A', project_a), ('B', project_b)):
    low, high = residual_range(project)
    print(f'Candidate {label}: residual from {low:.0f} to {high:.0f} counts')
    project.display.pattern('d20', x_min=10, x_max=40)

# %% [markdown]
# <a id="step-08"></a>8. Compare moment components. Both groups allow Mx, My and Mz on Co1 and only My on Co2. In 62.441 the moments of equivalent Co atoms cancel. In 62.448 they add up to a net moment. Candidate A gives 3.07 μB for Co1 and 2.540(39) μB for Co2. Candidate B gives 1.54(17) and −0.67(34) μB. A fully ordered high-spin Co²⁺ ion has a spin-only reference of about 3 μB. Orbital contributions and the material affect the measured moment. For comparison, Sazonov et al. measured 3.87(3) and 3.35(2) μB in Co₂SiO₄ at 2.5 K by single-crystal diffraction. The values from this powder fit differ, but candidate A is closer for both sites. The residual and reduced χ² give the direct comparison for this pattern. [Sazonov et al., Acta Cryst. B 65 (2009), Table 4](https://doi.org/10.1107/S0108768109042499).

# %%
for label, project in (('A', project_a), ('B', project_b)):
    print('Candidate', label, project.structures['cosio'].space_group_magn['name_uni'])
    print_moments(project)

# %% [markdown]
# <a id="step-09"></a>9. Choose a candidate. Candidate A gives reduced χ² 6.69 versus 62.85 for candidate B. The largest absolute residual from 10 to 40° is 175 counts for A and 1502 for B. These results favor candidate A for the starts used here. It is the known D20 model of lesson 5.1.

# %%
candidates = {'A': (project_a, result_a), 'B': (project_b, result_b)}
for label, (project, result) in candidates.items():
    low, high = residual_range(project)
    print(f'{label}: reduced χ² {result.reduced_chi_square:.2f}, residual {low:.0f} to {high:.0f} counts')
by_chi_square = min(candidates, key=lambda label: candidates[label][1].reduced_chi_square)
by_residual = min(candidates, key=lambda label: max(map(abs, residual_range(candidates[label][0]))))
print('Lowest reduced χ²:', by_chi_square, '· smallest residual from 10 to 40°:', by_residual)
# Compare the fitted moments with the single-crystal reference from step 8.
for label in sorted({by_chi_square, by_residual}):
    print('Moments of candidate', label)
    print_moments(candidates[label][0])
# Both statistics favour candidate A, and its moments are plausible. The report below shows it.
project = project_a

# %% [markdown]
# ## Result
#
# - Candidate A, 62.441: reduced χ² 6.69, residual from 10 to 40° between −140 and +175 counts, Co1 3.07 μB and Co2 2.540(39) μB.
# - Candidate B, 62.448: reduced χ² 62.85, residual between −151 and +1502 counts, Co1 1.54 μB and Co2 −0.67(34) μB.
# - Both fits have 31 free parameters. Candidate A starts from the example, at reduced χ² 36.23; candidate B starts from the values A fitted, at 116.30. The choice is candidate A, the model of lesson 5.1.
# - On the command line the candidates are the folders `cosio_candidate_a` and `cosio_candidate_b`, with `_fit_result.reduced_chi_square` about 6.69 and 62.85 in their `analysis/analysis.edi`.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.5. Type IV](https://easydiffraction.org/python/tutorials/lessons/5.5/)
