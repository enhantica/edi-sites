"""1.1. Open, save and find your way."""
# %% [markdown]
# # 1.1. Open, save and find your way
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/1.1/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/1.1/)
#
# ## What you will learn
#
# - Open and save a project.
# - Find the project, structure, experiment, analysis and report views.
# - Change an application preference (app only).

# %% [markdown]
# ## Starting state
#
# The example project pd-neut-cwl_lbco-hrpt from the collection: a measured LBCO pattern from HRPT, with its structure and a fit set up but not run. The app opens it from **Examples**. Python and the command line download it into a new empty folder. If your own project is open in the app, save it first. Downloads from the collection: pd-neut-cwl_lbco-hrpt, 16 kB.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LBCO example. The collection lists the example as pd-neut-cwl_lbco-hrpt, a project. It opens with its structure, its experiment and a fit set up, but not yet run.

# %%
edi.list_data('project')
path = edi.download_data('pd-neut-cwl_lbco-hrpt', destination='data')
project = edi.Project.load(path)

# %% [markdown]
# <a id="step-02"></a>2. Find its structure. The project has one structure, lbco: its space group, cell and atom sites. Python lists the structure names and draws lbco. The command line prints its file.

# %%
project.structures.show_names()
# The view is HTML that loads its drawing library from the internet. Open the notebook in
# Jupyter or VS Code with an internet connection to see it and the charts of later steps.
project.display.structure('lbco')

# %% [markdown]
# <a id="step-03"></a>3. Find its experiment. The project has one experiment, hrpt: the HRPT instrument and its measured pattern. Python plots the measured points, the calculated curve of the starting model, its background and the reflection ticks. The command line prints the instrument lines and the first rows of measured data.

# %%
project.experiments.show_names()
project.display.pattern('hrpt')

# %% [markdown]
# <a id="step-04"></a>4. Find its Analysis view. A free parameter is one the fit changes. This example has 15: the cell length, three B iso values, the peak widths, the 2θ offset, the scale and five background points. The B iso of Ba is not free: the constraint `biso_Ba = biso_La` makes it follow La.

# %%
project.display.parameters.free()

# %% [markdown]
# <a id="step-05"></a>5. Find its Report view. The report collects the structure, the experiment and the fit. The example is not fitted yet, so the report reads "Not fitted yet" where the fit results go after a fit. Python and the command line save it as reports/pd-neut-cwl_lbco-hrpt.html in the project. The check lists it as current, and the command line exits with status 0. A later change to the project makes it out of date, and the check then exits with status 1.

# %%
# Save the report into the project's reports folder, then check that it matches the project.
print(project.report.save())
print(project.report.check())
project.report

# %% [markdown]
# <a id="step-06"></a>6. Change one display preference. A preference belongs to the app, so Python and the command line have no such step. *Not available in the Python version.*

# %% [markdown]
# <a id="step-07"></a>7. Save a working copy. The copy holds the same measured data as the example: 3098 points, with the wavelength 1.494 Å.

# %%
import numpy as np

project.save_as('lbco_hrpt_copy')
print('working on:', project.location)
# Open the copy and compare its measured data with the downloaded example's.
copy = edi.Project.load('lbco_hrpt_copy')
original = edi.Project.load(path)
measured = copy.experiments['hrpt'].data.intensity_meas
print('measured points:', len(measured))
print('same measured data:',
      np.array_equal(measured, original.experiments['hrpt'].data.intensity_meas))
print(copy.experiments['hrpt'].instrument.setup_wavelength)

# %% [markdown]
# <a id="step-08"></a>8. Restore the original preference. A preference belongs to the app, so Python and the command line have no such step. *Not available in the Python version.*

# %% [markdown]
# <a id="step-09"></a>9. Restore the project that was open before the tour. Python and the command line open no project of their own before the lesson, so there is nothing to restore. *Not available in the Python version.*

# %% [markdown]
# ## Result
#
# - The working copy `lbco_hrpt_copy` holds the same measured HRPT data as the example, 3098 points, and the wavelength `_instrument.setup_wavelength 1.494` (Å).

# %% [markdown]
# ## Next
#
# [1.2. Your first calculated pattern](https://easydiffraction.org/python/tutorials/lessons/1.2/)
