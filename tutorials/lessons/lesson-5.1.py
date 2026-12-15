"""5.1. Fit a known structure."""
# %% [markdown]
# # 5.1. Fit a known structure
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.1/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.1/)
#
# **Before this** [2.2. Load from CIF and check it against the hand-built model](https://easydiffraction.org/python/tutorials/lessons/2.2/), [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
#
# ## What you will learn
#
# - Read a magnetic group and k vector.
# - Fit magnetic moments in a known model.

# %% [markdown]
# ## Starting state
#
# Use the D20 example at 2.3 K, with its known magnetic model and its free parameters.
#
# - Case `pd-neut-cwl_cosio-d20_2k`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied low-temperature project.

# %%
path = edi.download_data('pd-neut-cwl_cosio-d20_2k', destination='data')
project = edi.Project.load(path)
structure = project.structures['cosio']
experiment = project.experiments['d20']

# %% [markdown]
# <a id="step-02"></a>2. Inspect the magnetic group. The magnetic space group is the symmetry of the atoms together with the directions of their moments. This one is BNS number 62.441, Pnma.1 in the UNI notation (`number_bns` and `name_uni`): it keeps every symmetry operation of the crystal group Pnma.

# %%
structure.space_group_magn

# %% [markdown]
# <a id="step-03"></a>3. Read the propagation vector. The propagation vector k says how the magnetic order repeats from cell to cell. Here k is 0,0,0: the magnetic cell is the same as the crystal cell.

# %%
structure.parent_propagation_vector['1'].kxkykz

# %% [markdown]
# <a id="step-04"></a>4. Inspect the Co moment rows. Mx, My and Mz are the moment components along a, b and c, in μB. The symmetry form says what the magnetic group allows: Co1 (Mx,My,Mz) may point in any direction; Co2 (0,My,0) may point only along b. Every free component starts at 2.0 μB.

# %%
for moment in structure.atom_site_moment:
    components = moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z
    print(moment.id, moment.symmform, *components)

# %% [markdown]
# <a id="step-05"></a>5. Run the prepared magnetic fit. The fit has 31 free parameters. The automatic background is estimated first and held fixed during the fit. The reduced χ² drops from 36.23 to 6.69.

# %%
project.analysis.fit()
# The results show in a notebook front end that renders HTML, such as JupyterLab or VS Code.
# Its charts load their libraries from the web, so they need an internet connection.
project.display.fit.results()

# %% [markdown]
# <a id="step-06"></a>6. Inspect the fitted Co2 moment. My of Co2, its moment along b, is now 2.540(39) μB; it started at 2.0 μB. Co1 is about 0.93, 2.93 and −0.04 μB.

# %%
structure.atom_site_moment['Co2'].crystalaxis_y

# %% [markdown]
# <a id="step-07"></a>7. Inspect the magnetic contribution to the pattern. Neutrons are scattered by the atoms' nuclei, giving the nuclear peaks, and by the magnetic moments of unpaired electrons, giving the magnetic peaks. The chart has two tick rows under the pattern. The upper, orange row, labelled cosio, marks the nuclear reflections. The lower, teal row marks the magnetic ones: it is labelled cosio (magnetic) in Python and in the command line report, and has a magnet icon in the App. The first peak, 1 0 0 at 2θ 10.78°, has a teal tick and no orange tick. Its nuclear F² calc is 0 and its magnetic |F_M⊥|² calc about 7.0, so the peak is purely magnetic. The Reflections table of the command line report has the same two columns.

# %%
reflections = experiment.refln
# The reflections in the chart's range, 10 to 40°, with a magnetic contribution
rows = [
    row
    for row in range(len(reflections.two_theta))
    if 10 <= reflections.two_theta[row] <= 40 and reflections.f_m_perp_squared_calc[row] > 1
]
print('h k l   2θ (°)   nuclear F²   magnetic F²')
for row in rows:
    hkl = reflections.index_h[row], reflections.index_k[row], reflections.index_l[row]
    print(
        *hkl,
        f'{reflections.two_theta[row]:7.2f}',
        f'{reflections.f_squared_calc[row]:10.1f}',
        f'{reflections.f_m_perp_squared_calc[row]:10.1f}',
    )
project.display.pattern('d20', x_min=10, x_max=40)

# %% [markdown]
# ## Result
#
# - The magnetic group is BNS 62.441 (Pnma.1), with k = 0,0,0.
# - After the fit: Co2 My 2.540(39) μB, along b, and reduced χ² 6.69.
# - The peak at 2θ 10.78°, 1 0 0, is purely magnetic: nuclear F² 0, magnetic F² about 7.0.
# - On the command line, `cosio/structures/cosio.edi` holds the group (`_space_group_magn.number_BNS 62.441`), k and the moment rows; `cosio/analysis/analysis.edi` holds `_fit_result.reduced_chi_square`.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.2. Find k](https://easydiffraction.org/python/tutorials/lessons/5.2/)
