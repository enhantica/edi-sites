"""4.1. Load reflections and set the experiment."""
# %% [markdown]
# # 4.1. Load reflections and set the experiment
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/4.1/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/4.1/)
#
# **Before this** [2.2. Load from CIF and check it against the hand-built model](https://easydiffraction.org/python/tutorials/lessons/2.2/), [3.1. Load powder data and set the experiment](https://easydiffraction.org/python/tutorials/lessons/3.1/)
#
# ## What you will learn
#
# - Load Miller indices and measured intensities.
# - Read the symmetry settings that decide which reflections are used.
# - Exclude by index and d range.

# %% [markdown]
# ## Starting state
#
# The App and the command line open the HEiDi project without measured data: the Tb₂Ti₂O₇ structure and the HEiDi experiment settings. Python builds a new project from the structure file. All three then load the HEiDi reflections file themselves.
#
# - Case `sc-neut-cwl_tb2ti2o7-heidi_simulation`: `analysis/analysis.edi`, `experiments/heidi.edi`, `project.edi`, `structures/tb2ti2o7.edi`
# - Case `sc-neut-cwl_tb2ti2o7-heidi_exclusions`: `analysis/analysis.edi`, `experiments/heidi.edi`, `project.edi`, `structures/tb2ti2o7.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the HEiDi structure and experiment start. For Python or the command line, install EasyDiffraction with reflection admission. In the environment you will use, run `python -m pip install easydiffraction==2026.11.31 --extra-index-url https://download.easydiffraction.org/pypi/simple/`. If you already opened the notebook, restart its kernel after installing. An existing installation with reflection admission also works. The App and the command line open the HEiDi project without measured data. Python builds a new project from the structure file. The next steps load the reflections into it.

# %%
if not hasattr(edi.Project, "reflection_admission"):
    raise RuntimeError('Install EasyDiffraction 2026.11.31 as shown above and restart the notebook kernel.')

project = edi.Project(name='tb2ti2o7_heidi')
path = edi.download_data('sc-neut-cwl_tb2ti2o7-heidi-tb2ti2o7', destination='data')
project.structures.add_from_cif_path(path)
structure = project.structures['tb2ti2o7']

# %% [markdown]
# <a id="step-02"></a>2. Select the single-crystal experiment type. The type is single crystal, constant wavelength, neutron and Bragg.

# %%
# The type the experiment gets when the next step loads its reflections
experiment_type = {
[source line withheld]
    'beam_mode': 'constant wavelength',
    'radiation_probe': 'neutron',
    'scattering_type': 'bragg',
}

# %% [markdown]
# <a id="step-03"></a>3. Load the HEiDi reflections. In Python, loading the file creates the experiment; then set the HEiDi wavelength, 0.793 Å, and link the structure with scale 4. On the command line, add the reflections loop to the experiment file and remove its calculation limit, since the measured reflections now set what is calculated. In the App, load the file into the experiment `heidi`, which already holds the wavelength and the scale.

# %%
data_path = edi.download_data('sc-neut-cwl_tb2ti2o7-heidi-heidi-data', destination='data')
project.experiments.add_from_data_path(name='heidi', data_path=data_path, **experiment_type)
experiment = project.experiments['heidi']
# The HEiDi wavelength in Å and the structure's scale, as in the example
experiment.instrument.setup_wavelength = 0.793
experiment.linked_structures.create(structure_id='tb2ti2o7', scale=4)

# %% [markdown]
# <a id="step-04"></a>4. Inspect h, k and l and the measured F². There are 220 reflections. The first rows are 1 1 1, 2 2 0 and 3 1 1.

# %%
reflections = experiment.refln
print(len(reflections.index_h), 'reflections; the first ten (h k l, measured F²):')
for row in range(10):
    hkl = reflections.index_h[row], reflections.index_k[row], reflections.index_l[row]
    print(*hkl, reflections.intensity_meas[row])

# %% [markdown]
# <a id="step-05"></a>5. Inspect the symmetry settings that decide which reflections are used. Merge none keeps every measured row as its own observation, repeats and symmetry equivalents included. edi's unique count is then the number of rows left after exclusions and absences: 220 here. It does not test the indices against the space group, so two rows of equivalent reflections would count twice. In this data the 220 rows happen to be 220 different reflections under Fd-3m. A merge by point group or Laue class averages the equivalents, and unique then counts the merged reflections. Absences include keeps the reflections the space group Fd-3m forbids; this data has none, so 0 are absent and all 220 are used. `_reflns.number_gt` on the command line is a different count: the 183 reflections with F² above twice its s.u.

# %%
print('Space group:', structure.space_group.name_h_m)
# Unset values read as their defaults.
print('Merge of equivalents:', experiment.reflns_merge or 'none')
print('Systematic absences:', experiment.reflns_absences or 'include')
admission = project.reflection_admission('heidi')
print({key: admission[key] for key in ('measured', 'unique', 'used', 'absent')})

# %% [markdown]
# <a id="step-06"></a>6. Leave reflections 1 1 1 and 4 0 0 out of the fit.

# %%
experiment.excluded_reflections = [(1, 1, 1), (4, 0, 0)]
experiment.excluded_reflections

# %% [markdown]
# <a id="step-07"></a>7. Leave out the reflections with d from 0.85 to 0.90 Å.

# %%
experiment.excluded_regions = [(0.85, 0.90, 'd_spacing')]
experiment.excluded_regions

# %% [markdown]
# <a id="step-08"></a>8. Check the excluded reflections. 220 are measured, 210 used and 10 excluded: 1 1 1 and 4 0 0 by index, and 8 reflections by the d range. The calculation still covers all 220 reflections, so the command line prints 220 points; the fit uses 210. Lesson 4.2 uses a fresh HEiDi project with all 220 reflections available to the fit.

# %%
admission = project.reflection_admission('heidi')
counts = admission['measured'], admission['used'], admission['excluded']
print('{} measured, {} used, {} excluded:'.format(*counts))
for row, status in enumerate(admission['status']):
    if status == 'x':
        hkl = reflections.index_h[row], reflections.index_k[row], reflections.index_l[row]
        reason = 'by index' if hkl in experiment.excluded_reflections else 'by d range'
        print(*hkl, f'd = {reflections.d_spacing[row]:.4f} Å', reason)

# %% [markdown]
# ## Result
#
# - 220 reflections measured, 210 used and 10 excluded.
# - Excluded by index: 1 1 1 (d = 5.8486 Å) and 4 0 0 (d = 2.5325 Å).
# - Excluded by the d range 0.85 to 0.90 Å: 8 8 0, 11 3 1, 9 7 1, 9 5 5, 10 6 0, 9 7 3, 11 3 3 and 10 6 2, with d from 0.8561 to 0.8954 Å.
# - On the command line, `tb/experiments/heidi.edi` holds the counts as `_reflns.number_measured 220`, `_reflns.number_total 210` and `_reflns.number_excluded 10`.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [4.2. Your first single-crystal fit](https://easydiffraction.org/python/tutorials/lessons/4.2/)
