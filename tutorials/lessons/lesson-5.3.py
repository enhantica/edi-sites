"""5.3. Choose a magnetic group."""
# %% [markdown]
# # 5.3. Choose a magnetic group
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.3/)
#
# **Before this** [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/), [5.2. Find k](https://easydiffraction.org/python/tutorials/lessons/5.2/)
#
# ## What you will learn
#
# - Read the group–subgroup graph and identify the maximal magnetic groups.
# - Find the moment components each magnetic group allows on each site.
# - Add a candidate magnetic group and calculate its pattern.

# %% [markdown]
# ## Starting state
#
# Build the project of lesson 5.2 again with the same Co₂SiO₄ structure and the 2.3 K powder pattern.
#
# - Case `pd-neut-cwl_cosio-d20_2k`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`
# - Case `pd-neut-cwl_cosio-d20`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Build the project of lesson 5.2 again, without the magnetic model. For Python and the command line, use EasyDiffraction 26.19 or later, installed as in lesson 1.1. It is the project of lesson 5.2: the Co₂SiO₄ structure with no magnetic model and the D20 pattern measured at 2.3 K.

# %%
if not (hasattr(edi, 'magnetic_candidate_graph') and hasattr(edi, 'magnetic_candidate_moments')):
    raise RuntimeError('Use an EasyDiffraction build with the magnetic symmetry graph. See the setup instructions above.')

# The Co2SiO4 crystal structure, with no magnetic model, and the pattern measured at 2.3 K.
project = edi.Project(name='cosio_2k_no_moments')
path = edi.download_data('pd-neut-cwl_cosio-d20-cosio', destination='data')
project.structures.add_from_cif_path(path)
path = edi.download_data('pd-neut-cwl_cosio-d20_2k-d20', destination='data')
project.experiments.add_from_edi_path(path)
structure = project.structures['cosio']
experiment = project.experiments['d20']

# %% [markdown]
# <a id="step-02"></a>2. Open magnetic symmetry analysis. Use cosio as the parent structure. The magnetic sites in this example are Co1 and Co2.

# %%
parent = 'cosio'
print('Parent:', parent)


# %% [markdown]
# <a id="step-03"></a>3. Enter k = (0,0,0). Use Γ, k = (0,0,0), the vector lesson 5.2 chose because it indexes 6 marks in one parent cell. It is rank 705 in the full search. The App highlights buildable special points such as Γ.

# %%
k = '0,0,0'
graph = edi.magnetic_candidate_graph(project, parent, k)
print(f'{graph.cell} ({graph.parent_cells} parent cell), sites {", ".join(graph.sites)}')


# %% [markdown]
# <a id="step-04"></a>4. Inspect the group–subgroup graph. Each node is a magnetic subgroup for this k. An edge leads from a node to a subgroup below it. At the top, the grey parent Pnma.1′ (62.442) includes time reversal on its own, which forces every moment to zero.

# %%
print('Grey parent:', graph.parent['bns'], graph.parent['name'])
print('Node   BNS      Subgroup nodes')
for index, row in enumerate(graph.nodes):
    print(f"{index:4}   {row['bns']:7}  {row['subgroups']}")


# %% [markdown]
# <a id="step-05"></a>5. Keep the maximal groups. Keep the 8 groups at level 1, which are the maximal candidates that allow moments. For k = (0,0,0), each of these comes from one irreducible representation of Pnma, one independent way moments can transform under its symmetry operations.

# %%
maximal = [(index, group) for index, group in enumerate(graph.nodes) if group['level'] == 1]
for index, group in maximal:
    print(index, group['bns'], group['name'])


# %% [markdown]
# <a id="step-06"></a>6. Inspect the moment components each group allows. Read the allowed components for Co1 and Co2. Type I means none of the operations includes time reversal. Pnma (62.441) is type I and allows Mx, My and Mz on Co1 and only My on Co2.

# %%
for index, group in maximal:
    print(group['bns'], edi.magnetic_candidate_moments(graph, index))


# %% [markdown]
# <a id="step-07"></a>7. Choose group 62.441, add it and calculate the pattern. Choose Pnma (62.441), the group used by the known D20 model. Add starts the allowed moment components and enables the new structure in the experiment. Check the calculated intensity at 2θ 10.6953°, then compare it with the measured 1642.9 counts. The command line saves the candidate in the new `candidate` folder.

# %%
node = next(index for index, row in maximal if row['bns'] == '62.441')
added = edi.add_magnetic_candidates(project, parent, graph, [node])
print('Added:', ', '.join(added['added']))
for link in experiment.linked_structures:
    print(link.structure_id, 'enabled' if link.enabled else 'disabled')
project.calculate()
# View the result in JupyterLab or VS Code, with an internet connection.
project.display.pattern('d20')
# 2θ, measured intensity and calculated intensity at the first measured peak
data = experiment.data
row = min(range(len(data.two_theta)), key=lambda index: abs(data.two_theta[index] - 10.6953))
print(f'{data.two_theta[row]:.4f}°  {data.intensity_meas[row]:.1f}  {data.intensity_calc[row]:.1f} counts')


# %% [markdown]
# ## Result
#
# - The grey parent 62.442 allows no moment. There are 8 maximal candidates that allow moments. The 62.441 candidate allows Mx, My and Mz on Co1 and only My on Co2.
# - The experiment keeps the original cosio link disabled and enables the new magnetic structure. The calculation now gives a magnetic peak at 2θ 10.6953°.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.4. Compare candidates](https://easydiffraction.org/python/tutorials/lessons/5.4/)
