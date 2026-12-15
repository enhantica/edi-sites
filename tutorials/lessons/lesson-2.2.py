"""2.2. Load from CIF and check it against the hand-built model."""
# %% [markdown]
# # 2.2. Load from CIF and check it against the hand-built model
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/2.2/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/2.2/)
#
# **Before this** [1.2. Your first calculated pattern](https://easydiffraction.org/python/tutorials/lessons/1.2/), [2.1. Build a structure by hand](https://easydiffraction.org/python/tutorials/lessons/2.1/)
#
# ## What you will learn
#
# - Import a CIF structure.
# - Compare patterns under identical settings.

# %% [markdown]
# ## Starting state
#
# Start from a new empty project. The lesson loads lbco from app/tutorials/files/lbco.cif (catalogue input tutorial-lbco), then the HRPT calculation experiment from the collection. The model built by hand in 2.1 is the comparison. Downloads from the collection: tutorial-lbco, 0.5 kB; pd-neut-cwl_lbco_simulation-hrpt, 0.8 kB; pd-neut-cwl_lbco_simulation, 1.6 kB.
#

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Create a new empty project. The project is named lbco_cif. The structure it imports next takes its name from the file: lbco.

# %%
project = edi.Project(name='lbco_cif')

# %% [markdown]
# <a id="step-02"></a>2. Import lbco.cif. The file's first line, `data_lbco`, names the structure lbco. Python reads the file and draws the structure. The command line copies the file into the project; edi reads it when it calculates in step 5.

# %%
cif = edi.download_data('tutorial-lbco', destination='data')
project.structures.add_from_cif_path(cif)
structure = project.structures['lbco']
# The view needs a notebook with an internet connection, as in lesson 1.1, step 2.
project.display.structure('lbco')

# %% [markdown]
# <a id="step-03"></a>3. Load the HRPT experiment pd-neut-cwl_lbco_simulation-hrpt from the web. The experiment hrpt is the HRPT calculation experiment of lesson 2.1, with no measured data.

# %%
path = edi.download_data('pd-neut-cwl_lbco_simulation-hrpt', destination='data')
project.experiments.add_from_edi_path(path)
experiment = project.experiments['hrpt']

# %% [markdown]
# <a id="step-04"></a>4. Check that hrpt links lbco at scale 10.

# %%
print(experiment.linked_structures['lbco'].scale)

# %% [markdown]
# <a id="step-05"></a>5. Calculate the imported model’s pattern. The chart shows the calculated intensity against 2θ. Its tallest point is at 2θ = 38.95°, intensity 4134.25, as in lessons 1.2 and 2.1.

# %%
import numpy as np

project.calculate()
project.display.pattern('hrpt')
imported_data = experiment.data
tallest = np.argmax(imported_data.intensity_calc)
print(f'tallest point: 2θ = {imported_data.two_theta[tallest]:.2f}°, '
      f'intensity = {imported_data.intensity_calc[tallest]:.2f}')

# %% [markdown]
# <a id="step-06"></a>6. Compare it with the hand-built pattern of lesson 2.1. The LBCO calculation example stands in for the 2.1 project: its structure has the same space group, cell and sites as the one you built, and lesson 2.1 ended at the same tallest point. Both patterns use the same 3001-point grid, and the largest intensity difference between them is 0: the imported model gives the same pattern.

# %%
# The simulation example holds the same model as the one built by hand in 2.1.
control = edi.Project.load(edi.download_data('pd-neut-cwl_lbco_simulation', destination='data'))
control.calculate()
control_data = control.experiments['hrpt'].data
# True when both patterns have the same 2θ points.
print('same grid:', np.array_equal(control_data.two_theta, imported_data.two_theta))
print('points:', len(imported_data.two_theta))
# 0.0 when the two calculated intensities agree at every point.
difference = np.abs(
    np.asarray(control_data.intensity_calc) - np.asarray(imported_data.intensity_calc)
)
print('largest difference:', difference.max())

# %% [markdown]
# ## Result
#
# - The imported lbco gives the same pattern as the supplied simulation example, which holds the model built by hand in 2.1. Both have the same 3001-point grid, and the largest intensity difference is 0.0.
# - Accept 2θ within ±0.01°, intensities within ±0.01 and a largest intensity difference below 0.01; the point count matches exactly.

# %% [markdown]
# ## Next
#
# [2.3. Atom positions and occupancies](https://easydiffraction.org/python/tutorials/lessons/2.3/)
