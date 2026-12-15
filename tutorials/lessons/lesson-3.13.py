"""3.13. Save a project as a NeXus file."""
# %% [markdown]
# # 3.13. Save a project as a NeXus file
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.13/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.13/)
#
# **Before this** [3.1. Load powder data and set the experiment](https://easydiffraction.org/python/tutorials/lessons/3.1/), [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
#
# ## What you will learn
#
# - Save a project as one NeXus (HDF5) file.
# - Open a project from a NeXus file and fit it.

# %% [markdown]
# ## Starting state
#
# Start from the HRPT fitting example. Downloads from the collection: pd-neut-cwl_lbco-hrpt, 16 kB.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LBCO example. The example is a project folder with four files and the HRPT pattern in its experiment.

# %%
path = edi.download_data('pd-neut-cwl_lbco-hrpt', destination='data')
project = edi.Project.load(path)

# %% [markdown]
# <a id="step-02"></a>2. Save the project as a NeXus file. The file keeps the project's files unchanged in `/entry/edi_project`, and beside them each experiment's measured and calculated pattern as NeXus data, which other programs that read NeXus can plot. Python's `save_as` writes a NeXus file when the name ends in `.h5`, and later saves rewrite it; the command line's `export` writes one too.

# %%
project.save_as('lbco.h5')
# Every HDF5 file starts with the same eight bytes; the three after the first spell HDF.
print(open('lbco.h5', 'rb').read(4)[1:].decode())

# %% [markdown]
# <a id="step-03"></a>3. Open the NeXus file and fit it. edi opens a NeXus project the way it opens a project zip, from a temporary folder, and **Save** writes the file again. The 15 free parameters fit to a reduced χ² of 1.30.

# %%
project = edi.Project.load('lbco.h5')
result = project.analysis.fit()
print(f"{len(result.values)} free parameters, reduced χ² {result.reduced_chi_square:.2f}")

# %% [markdown]
# ## Result
#
# - `lbco.h5` starts with the HDF5 signature: its bytes 2 to 4 read `HDF`.
# - The project opened from `lbco.h5` fits 15 free parameters to a reduced χ² of 1.30.
# - Accept a reduced χ² from 1.29 to 1.31; the free-parameter count matches exactly.
