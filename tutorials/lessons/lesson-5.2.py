"""5.2. Find k."""
# %% [markdown]
# # 5.2. Find k
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.2/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.2/)
#
# **Before this** [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/), [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
#
# ## What you will learn
#
# - Find the measured peaks that a model without magnetic moments leaves unexplained.
# - Mark the peaks and compare the ranked propagation vectors.
# - Check that a propagation vector puts a reflection under an unexplained peak.

# %% [markdown]
# ## Starting state
#
# Build a project from the Co₂SiO₄ crystal structure, with no magnetic model, and the D20 pattern measured at 2.3 K.
#
# - Case `pd-neut-cwl_cosio-d20_2k`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`
# - Case `pd-neut-cwl_cosio-d20`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Build the project without the magnetic model. For Python and the command line, use EasyDiffraction 26.19 or later, installed as in lesson 1.1. Neutrons are scattered by the atoms' nuclei, which gives the nuclear peaks, and by the magnetic moments of unpaired electrons, which gives the magnetic peaks. The structure has no magnetic model yet, so every calculated peak is a nuclear one.

# %%
if not (hasattr(edi, 'magnetic_mark_candidates') and hasattr(edi, 'magnetic_k_search')):
    raise RuntimeError('Use an EasyDiffraction build with the magnetic k search. See the setup instructions above.')

# The Co2SiO4 crystal structure, with no magnetic model, and the pattern measured at 2.3 K.
project = edi.Project(name='cosio_2k_no_moments')
path = edi.download_data('pd-neut-cwl_cosio-d20-cosio', destination='data')
project.structures.add_from_cif_path(path)
path = edi.download_data('pd-neut-cwl_cosio-d20_2k-d20', destination='data')
project.experiments.add_from_edi_path(path)
structure = project.structures['cosio']
experiment = project.experiments['d20']

# %% [markdown]
# <a id="step-02"></a>2. Calculate the pattern without the magnetic model. The chart shows the measured pattern, the calculated pattern and their difference below them. The calculated curve has only the nuclear peaks, from the atoms' nuclei. The first measured peak, at 2θ about 10.7°, has no calculated peak under it: about 1640 counts measured against about 460 calculated. A missing calculated peak alone does not make it magnetic. Here the pattern is measured at 2.3 K, and lesson 5.1 fits it with a known magnetic model, so this peak is a candidate magnetic peak.

# %%
project.calculate()
# The results show in a notebook front end that renders HTML, such as JupyterLab or VS Code.
# Its charts load their libraries from the web, so they need an internet connection.
project.display.pattern('d20')
# 2θ, measured and calculated intensity at the first measured peak, near 10.7°
data = experiment.data
for row in range(len(data.two_theta)):
    if 10.5 <= data.two_theta[row] <= 10.9:
        print(f'{data.two_theta[row]:.4f}', f'{data.intensity_meas[row]:.1f}', f'{data.intensity_calc[row]:.1f}')

# %% [markdown]
# <a id="step-03"></a>3. Mark the unexplained peaks. Keep the suggested marks for this example. There are 7, starting at 2θ about 10.70° and d about 10.32 Å.

# %%
peaks = edi.magnetic_mark_candidates(project, 'd20', 'cosio')
marks = [peak for peak in peaks if peak['suggested']]
for peak in marks:
    print(f"{peak['index']:3}  2θ {peak['x']:.2f}°  d {peak['d']:.2f} Å")


# %% [markdown]
# <a id="step-04"></a>4. Run Find k. A propagation vector k says how the magnetic order repeats from one crystal cell to the next. Search using the 7 marks from the previous step. The full results include vectors that need cells too large for the App to build.

# %%
ranked = edi.magnetic_k_search(project, 'd20', 'cosio', [peak['index'] for peak in marks])
print(f'{len(ranked)} ranked vectors')


# %% [markdown]
# <a id="step-05"></a>5. Inspect the ranked vectors. Γ, k = (0,0,0), indexes 6 of the 7 marks in a single parent cell. The first 3 buildable vectors that index all 7 require 36 to 40 parent cells. Try Γ first for its smaller cell. Keep the unmatched mark near 115.90° for the magnetic pattern check.

# %%
gamma = next(row for row in ranked if row['k'] == '0,0,0')
full_matches = [
    row for row in ranked
    if row['explained'] == len(marks) and row['verdict'] == 'buildable'
]
print('k          indexed  parent cells  worst misfit')
for row in [gamma, *full_matches[:3]]:
    print(row['k'], row['explained'], row['parent_cells'], f"{row['worst_misfit']:.2f}", sep='  ')
print('Mark and role with Γ')
for number, (mark, role) in enumerate(zip(marks, gamma['roles'], strict=True), start=1):
    print(number, mark['x'], role)


# %% [markdown]
# <a id="step-06"></a>6. Take k = (0,0,0) as the candidate vector. In Python and on the command line, enter the Γ vector inspected in step 5. With k = 0,0,0 a magnetic peak sits at an h k l of the crystal cell. 1 0 0, which Pnma forbids for nuclear scattering, has d = a = 10.3 Å and falls at 2θ 10.71° with the 2θ offset: under the unexplained peak. The calculated pattern does not change yet; the next lesson adds the magnetic group. In the App you read the same pair in the **k-vector search** table, and nothing is applied in this step.

# %%
import math

structure.parent_propagation_vector = {'1': gamma['k']}
print('k =', structure.parent_propagation_vector['1'].kxkykz)
# Where 1 0 0 falls: d = a for an orthorhombic cell, then 2θ from the wavelength and the 2θ offset
d = structure.cell.length_a.value
wavelength = experiment.instrument.setup_wavelength.value
offset = experiment.instrument.calib_twotheta_offset.value
two_theta = 2 * math.degrees(math.asin(wavelength / (2 * d))) + offset
print(f'1 0 0: d = {d:.2f} Å, 2θ = {two_theta:.2f}°')

# %% [markdown]
# ## Result
#
# - The model without magnetic moments leaves the first measured peak, at 2θ about 10.7°, unexplained.
# - Seven marked peaks, the first at 2θ about 10.70° and d about 10.32 Å; Γ, k = (0,0,0), indexes 6 of them with the crystal cell.
# - With k = 0,0,0, reflection 1 0 0 (d = 10.3 Å) falls at 2θ 10.71°, under the unexplained peak.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.3. Choose a magnetic group](https://easydiffraction.org/python/tutorials/lessons/5.3/)
