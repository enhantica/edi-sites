"""6.2. Joint fit of neutron and X-ray data."""
# %% [markdown]
# # 6.2. Joint fit of neutron and X-ray data
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.2/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.2/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.10. X-ray data](https://easydiffraction.org/python/tutorials/lessons/3.10/)
#
# ## What you will learn
#
# - Read how one structure is linked to two experiments.
# - Read the joint-fit weights and where you set them.
# - Tell the statistics of the whole joint fit from those of each experiment.

# %% [markdown]
# ## Starting state
#
# Use the PbSO₄ D1A and laboratory catalogue start. Keep the same measurement files when comparing weights.
#
# - Case `pd-neut-xray-cwl_pbso4-d1a-lab`: `analysis/analysis.edi`, `experiments/d1a.edi`, `experiments/lab.edi`, `project.edi`, `structures/pbso4.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied two-probe project.

# %%
path = edi.download_data('pd-neut-xray-cwl_pbso4-d1a-lab', destination='data')
project = edi.Project.load(path)
# d1a is the neutron experiment, lab the X-ray one
print(project.experiments.names)

# %% [markdown]
# <a id="step-02"></a>2. Inspect the common structure link. The example comes with the links in place. In your own project, link the structure in each experiment.

# %%
# pbso4 is linked in both experiments, with one scale in each
for experiment in project.experiments:
    for link in experiment.linked_structures:
        print(experiment.name, link.structure_id, 'scale', link.scale.value)
# In your own project: experiment.linked_structures.create(structure_id='pbso4', scale=1.5)

# %% [markdown]
# <a id="step-03"></a>3. Check the joint fitting mode. The example comes in the joint mode already; this step shows where the mode is set.

# %%
# joint: both experiments are fitted at once, against one structure
print(project.analysis.fitting_mode)
# In your own project: project.analysis.fitting_mode = 'joint'

# %% [markdown]
# <a id="step-04"></a>4. Inspect the two experiment weights. The joint χ² adds up the χ² of every point of both patterns, and each experiment's points are multiplied by its weight. With 0.5 for **d1a** and 0.5 for **lab**, neither pattern is scaled against the other: each point counts by its own s.u. alone. Doubling one weight would double the part of that pattern's points in the joint χ². The weights come set in the example; in your own project you set them in the same place.

# %%
# Each experiment's weight in the joint χ²: 0.5 each, so neither pattern is scaled against the other
for experiment in project.experiments:
    print(experiment.name, experiment.dataset_weight)
# In your own project: project.experiments['lab'].dataset_weight = 0.5

# %% [markdown]
# <a id="step-05"></a>5. Run the prepared fit.

# %%
result = project.analysis.fit()
# The results view is HTML that loads a library from the internet. Open the notebook
# in Jupyter or VS Code with an internet connection to see it.
project.display.fit.results()

# %% [markdown]
# <a id="step-06"></a>6. Read the neutron result. The reduced χ², about 3.92, and the total Rwp, about 5.8 %, describe the whole joint fit. Both start from the same weighted χ² sum: over the points of both patterns, Σ w (y meas − y calc)² / σ², where w is the joint-fit weight of the point's experiment and σ the s.u. of y meas. The pooled reduced χ² divides that sum by the degrees of freedom, all the points less the free parameters. The pooled Rwp divides it by the weighted sum of the squared measured intensities, Σ w y meas² / σ², and takes the square root. Each experiment also has its own Rwp and χ², worked out from its points alone, without its weight.

# %%
# The whole fit: reduced χ² about 3.92, Rwp about 5.8 %
print('joint fit: reduced χ²', round(result.reduced_chi_square, 2), 'Rwp', round(result.rwp * 100, 2), '%')
# The neutron data alone: Rwp about 4.5 %, then the χ² sum of its points
for bank in result.banks:
    if bank.name == 'd1a':
        print(bank.name, bank.n_points, 'points, Rwp', round(bank.rwp * 100, 2), '%, χ²', round(bank.chi_square))
project.display.pattern('d1a')

# %% [markdown]
# <a id="step-07"></a>7. Read the X-ray result.

# %%
# The X-ray data: Rwp about 8.7 %, higher than the neutron one
for bank in result.banks:
    if bank.name == 'lab':
        print(bank.name, bank.n_points, 'points, Rwp', round(bank.rwp * 100, 2), '%, χ²', round(bank.chi_square))
project.display.pattern('lab')

# %% [markdown]
# ## Result
#
# - The whole joint fit: reduced χ² about 3.92 and Rwp about 5.8 %.
# - Each experiment's row: the experiment, its points, its Rwp as a fraction, then the χ² sum of its points.
# - `d1a 2910 0.044974 15457.6 …` from saved `pbso4/analysis/analysis.edi`: the neutron data, Rwp 4.5 %.
# - `lab 5799 0.0871064 18442.7 …` from saved `pbso4/analysis/analysis.edi`: the X-ray data, Rwp 8.7 %.
# - Compare your numbers within 0.1 %. Python prints the χ² of **d1a** as 15456 straight after its fit; the saved command-line row gives 15457.6, 0.01 % apart. The reduced χ² and each Rwp agree to the digits shown.

# %% [markdown]
# ## Next
#
# [6.3. Several detector banks](https://easydiffraction.org/python/tutorials/lessons/6.3/)
