"""1.3. The project file."""
# %% [markdown]
# # 1.3. The project file
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/1.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/1.3/)
#
# **Before this** [1.2. Your first calculated pattern](https://easydiffraction.org/python/tutorials/lessons/1.2/)
#
# ## What you will learn
#
# - Find the project and block files.
# - Edit an input safely.
# - Distinguish editable input from calculated output.

# %% [markdown]
# ## Starting state
#
# A fresh copy of the ready calculation example of lesson 1.2. Downloads from the collection: pd-neut-cwl_lbco_simulation, 1.6 kB.
#
# - Case `pd-neut-cwl_lbco_simulation`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LBCO calculation example. It is the calculation example of lesson 1.2. Python and the command line work on a copy in the folder sim, so the download stays as it was.

# %%
path = edi.download_data('pd-neut-cwl_lbco_simulation', destination='data')
project = edi.Project.load(path)
# Work on a copy: every later save writes to sim, not to the download.
project.save_as('sim')

# %% [markdown]
# <a id="step-02"></a>2. Locate project.edi. project.edi is the project's own file: its name, title, description and authors. The structure and the experiment have block files of their own, in the folders structures and experiments.

# %%
project_file = project.location / 'project.edi'
for file in sorted(project.location.rglob('*.edi')):
    print(file.relative_to(project.location))
print()
print(project_file.read_text())

# %% [markdown]
# <a id="step-03"></a>3. Inspect the structure block. Its first line, `data_lbco`, names the block, and the file is named after it: lbco.edi. Below come the structure's inputs: the space group, the cell and the atom sites.

# %%
print((project.location / 'structures' / 'lbco.edi').read_text())

# %% [markdown]
# <a id="step-04"></a>4. Inspect the experiment block. Its first line, `data_hrpt`, names the block and the file, hrpt.edi. Below come the experiment's inputs: the instrument, the peak profile, the 2θ range, the linked structure and the background.

# %%
print((project.location / 'experiments' / 'hrpt.edi').read_text())

# %% [markdown]
# <a id="step-05"></a>5. Show Editable. Python and the command line read the files themselves, so they have no Show setting. *Not available in the Python version.*

# %% [markdown]
# <a id="step-06"></a>6. Change only the project title in the editable metadata. Leave every other line as it is.

# %%
import shutil

# Keep the original file, so the change can be undone.
shutil.copy(project_file, 'project.edi.bak')
# Python changes the title and writes project.edi at once: the app's apply and save in one.
project.metadata.title = 'LBCO on HRPT, my copy'
project.save()

# %% [markdown]
# <a id="step-07"></a>7. Apply the change. Python and the command line wrote the change to project.edi in step 6. *Not available in the Python version.*

# %% [markdown]
# <a id="step-08"></a>8. Check the new title.

# %%
project = edi.Project.load(project.location)
print(project.metadata.title)

# %% [markdown]
# <a id="step-09"></a>9. Show Everything. Besides the inputs, edi writes output of its own: lines such as the file format version `_edi.schema_version` and the save times, and the calculated pattern. You read output; you never edit it.

# %%
# Lines edi writes itself on every save.
for line in project_file.read_text().splitlines():
    if line.startswith(('_edi.', '_metadata.created', '_metadata.last_modified')):
        print(line)
# The calculated pattern stays in memory: a Python save writes only inputs and the lines above.
project.calculate()
print(len(project.experiments['hrpt'].data.intensity_calc), 'calculated points in memory')
print('calculated pattern in hrpt.edi:',
      '_data_calc' in (project.location / 'experiments' / 'hrpt.edi').read_text())

# %% [markdown]
# <a id="step-10"></a>10. Undo the applied title change. Python and the command line take the change back from the backed-up file in the next step. *Not available in the Python version.*

# %% [markdown]
# <a id="step-11"></a>11. Restore the original title from the backed-up file. The app took the change back with Undo in step 10.

# %%
shutil.copy('project.edi.bak', project_file)
project = edi.Project.load(project.location)

# %% [markdown]
# <a id="step-12"></a>12. Check the restored title. The title reads La₀.₅Ba₀.₅CoO₃ [Pm-3m] · HRPT @ PSI again.

# %%
print(project.metadata.title)

# %% [markdown]
# ## Result
#
# - project.edi has its original title again: `_metadata.title "La₀.₅Ba₀.₅CoO₃ [Pm-3m] · HRPT @ PSI"`.
# - Input is what you edit: the title, the space group, the cell, the atom sites and the experiment settings. Output is what edi writes: `_edi.schema_version 3`, the save times and the calculated pattern. The command line keeps the calculated pattern in experiments/hrpt.edi after `edi calc`; a Python save leaves it out.

# %% [markdown]
# ## Next
#
# [2.1. Build a structure by hand](https://easydiffraction.org/python/tutorials/lessons/2.1/)
