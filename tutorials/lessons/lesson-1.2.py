"""1.2. Your first calculated pattern."""
# %% [markdown]
# # 1.2. Your first calculated pattern
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/1.2/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/1.2/)
#
# **Before this** [1.1. Open, save and find your way](https://easydiffraction.org/python/tutorials/lessons/1.1/)
#
# ## What you will learn
#
# - Read a calculated powder pattern without measured data.
# - Export and reopen a project ZIP.

# %% [markdown]
# ## Starting state
#
# Ready calculation example with LBCO already linked to HRPT. Downloads from the collection: pd-neut-cwl_lbco_simulation, 1.6 kB.
#
# - Case `pd-neut-cwl_lbco_simulation`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LBCO calculation example.

# %%
path = edi.download_data('pd-neut-cwl_lbco_simulation', destination='data')
project = edi.Project.load(path)

# %% [markdown]
# <a id="step-02"></a>2. Calculate the pattern. edi calculates the intensity at each point of the experiment's 2θ grid, from 10° to 160° in steps of 0.05°: 3001 points.

# %%
project.calculate()
data = project.experiments['hrpt'].data
print(len(data.two_theta), 'points from', data.two_theta[0], 'to', data.two_theta[-1], 'degrees')

# %% [markdown]
# <a id="step-03"></a>3. Inspect the calculated curve. The chart shows the calculated intensity against 2θ in degrees, over a flat background of 20. A tick below marks each reflection of lbco. There are no measured points. The tallest point is at 2θ = 38.95°, about 4134: the grid point nearest the top of the peak.

# %%
import numpy as np

# The chart is HTML that loads its plotting library from the internet. Open the notebook
# in Jupyter or VS Code with an internet connection to see it.
project.display.pattern('hrpt')
tallest = np.argmax(data.intensity_calc)
print(f'tallest point: 2θ = {data.two_theta[tallest]:.2f}°, intensity = {data.intensity_calc[tallest]:.2f}')

# %% [markdown]
# <a id="step-04"></a>4. Identify a reflection on the curve. The reflection under the tallest peak is (1 1 1) at 2θ = 38.96°. It is not the one with the largest F², (2 0 0) at 45.29°: a peak's height also depends on how many symmetry-equivalent reflections fall on it and on its angle.

# %%
refln = project.experiments['hrpt'].refln
# The reflection nearest the tallest point of the curve.
nearest = np.argmin(np.abs(np.asarray(refln.two_theta) - data.two_theta[tallest]))
h, k, l = refln.index_h[nearest], refln.index_k[nearest], refln.index_l[nearest]
two_theta = refln.two_theta[nearest]
print(f'Reflection ({h} {k} {l}) at 2θ = {two_theta:.2f}°')
project.display.pattern('hrpt', x_min=two_theta - 2, x_max=two_theta + 2)

# %% [markdown]
# <a id="step-05"></a>5. Export the project as a ZIP. The ZIP holds the project's four files: project.edi, the structure, the experiment and the analysis.

# %%
import zipfile

project.export_zip('lbco_simulation.zip')
print(zipfile.ZipFile('lbco_simulation.zip').namelist())

# %% [markdown]
# <a id="step-06"></a>6. Reopen the ZIP. edi reads the project from the ZIP and calculates it again. The tallest point is the same as in step 3: 2θ = 38.95°, about 4134.

# %%
project = edi.Project.load('lbco_simulation.zip')
project.calculate()
data = project.experiments['hrpt'].data
project.display.pattern('hrpt')
tallest = np.argmax(data.intensity_calc)
print(f'tallest point: 2θ = {data.two_theta[tallest]:.2f}°, intensity = {data.intensity_calc[tallest]:.2f}')

# %% [markdown]
# ## Result
#
# - The calculated pattern has 3001 points, from 2θ = 10° to 160°. Its tallest point is at 2θ = 38.95°, intensity 4134.25, under the reflection (1 1 1) at 38.96°.
# - The project reopened from `lbco_simulation.zip` gives the same tallest point.
# - Accept 2θ within ±0.01° and intensities within ±0.01 of the values above; the point counts match exactly.

# %% [markdown]
# ## Next
#
# [1.3. The project file](https://easydiffraction.org/python/tutorials/lessons/1.3/)
