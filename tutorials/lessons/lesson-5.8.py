"""5.8. Fit CeB₆ with two propagation vectors."""
# %% [markdown]
# # 5.8. Fit CeB₆ with two propagation vectors
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.8/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.8/)
#
# **Before this** [5.1. Fit a known structure](https://easydiffraction.org/python/tutorials/lessons/5.1/), [5.3. Choose a magnetic group](https://easydiffraction.org/python/tutorials/lessons/5.3/)
#
# ## What you will learn
#
# - Read two propagation vectors in the basis of the same parent cell.
# - Recognize why a magnetic difference pattern needs a fixed scale when fitting moment sizes.
# - Refine two symmetry-mode amplitudes and compare their moment components with FullProf's Fourier refinement.

# %% [markdown]
# ## Starting state
#
# Use FullProf's CeB₆ D20 example. Subtracting the 3.8 K pattern from the 0.06 K pattern cancels the nuclear peaks.
#
# - Case `pd-neut-cwl_ceb6-d20`: `project.edi`, `analysis/analysis.edi`, `experiments/d20.edi`, `structures/ceb6.edi`, `structures/ceb6_55_360.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the CeB₆ example and select its magnetic structure.

# %%
path = edi.download_data('pd-neut-cwl_ceb6-d20', destination='data')
project = edi.Project.load(path)
structure = project.structures['ceb6_55_360']
experiment = project.experiments['d20']

# %% [markdown]
# <a id="step-02"></a>2. Read the two propagation vectors and the supercell. FullProf writes the terms at k₁, −k₁, k₂ and −k₂. Each negative vector supplies the conjugate term for its positive vector, so the real magnetic order has two independent members.

# %%
print('BNS:', structure.space_group_magn['number_bns'])
print('k₁:', structure.parent_propagation_vector['k1'].kxkykz)
print('k₂:', structure.parent_propagation_vector['k2'].kxkykz)
print('Supercell:', structure.parent_space_group['child_transform_pp_abc'])

# %% [markdown]
# <a id="step-03"></a>3. Check the fixed scale before fitting. FullProf's scale is divided by 32² because the magnetic cell contains 32 cubic cells and intensities are squared structure factors. The two mode amplitudes and the peak mixing η are free.

# %%
scale = experiment.linked_structures['ceb6_55_360'].scale
print(f'Scale {scale.value:.8f}, free: {scale.free}')

# %% [markdown]
# <a id="step-04"></a>4. Fit the difference pattern. Compare edi's Rwp of 3.95% with FullProf's 3.97%. The programs count different numbers of contributing points, so compare Rwp and the fitted moments directly.

# %%
result = project.analysis.fit()
print(f'Rwp {100 * result.rwp:.2f}%, reduced χ² {result.reduced_chi_square:.2f}')
project.display.fit.results()

# %% [markdown]
# <a id="step-05"></a>5. Compare the two fitted My components. FullProf gives 0.383(4) and 0.302(4) μB for these My components after the sign and orbit mapping. The CLI reports amplitudes. Divide mode 2 and mode 1 by −√8 to get My on Ce_1 and Ce_2, respectively. The moment lengths are √2 times My.

# %%
ce_1 = structure.atom_site_moment['Ce_1'].crystalaxis_y.value
ce_2 = structure.atom_site_moment['Ce_2'].crystalaxis_y.value
print(f'Ce_1 My {ce_1:.3f} μB')
print(f'Ce_2 My {ce_2:.3f} μB')

# %% [markdown]
# ## Result
#
# - The magnetic model holds two propagation vectors and uses the 4a × 4b × 2c supercell.
# - The fitted Ce_1 and Ce_2 My components are about 0.38 and 0.30 μB with the scale fixed.
# - The fit reaches Rwp about 3.95% against FullProf's 3.97%.

# %% [markdown]
# ## Next
#
# [5.9. Fit two arms of the Ho₂BaNiO₅ star](https://easydiffraction.org/python/tutorials/lessons/5.9/)
