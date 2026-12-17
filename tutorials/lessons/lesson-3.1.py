"""3.1. Load powder data and set the experiment."""
# %% [markdown]
# # 3.1. Load powder data and set the experiment
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.1/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.1/)
#
# **Before this** [1.1. Open, save and find your way](https://easydiffraction.org/python/tutorials/lessons/1.1/), [2.1. Build a structure by hand](https://easydiffraction.org/python/tutorials/lessons/2.1/)
#
# ## What you will learn
#
# - Check the experiment type before loading data, while it can still change.
# - Import measured powder data.
# - Set wavelength and instrument inputs.

# %% [markdown]
# ## Starting state
#
# The LBCO calculation example, and the measured HRPT data of the LBCO fitting example, both from the collection. You add an experiment named hrpt_measured for the data, with the wavelength of the fitting example, 1.494 Å.
#
# - Case `pd-neut-cwl_lbco_simulation`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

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
# <a id="step-02"></a>2. Create a separate powder experiment. In the app the new experiment appears when you click Create. In Python the settings are collected first, and `hrpt_measured` is created with its data at step 6. On the command line the experiment is a new file in `experiments/`.

# %%
# The type is given when the experiment is created with its data, so collect it first.
settings = {'name': 'hrpt_measured', 'sample_form': 'powder'}

# %% [markdown]
# <a id="step-03"></a>3. Choose constant wavelength.

# %%
settings['beam_mode'] = 'constant wavelength'

# %% [markdown]
# <a id="step-04"></a>4. Choose neutron radiation.

# %%
settings['radiation_probe'] = 'neutron'

# %% [markdown]
# <a id="step-05"></a>5. Choose Bragg scattering.

# %%
settings['scattering_type'] = 'bragg'

# %% [markdown]
# <a id="step-06"></a>6. Load the measured HRPT data. In Python this step creates `hrpt_measured`. The data have 3098 points, from 10° to 164.85° in 2θ.

# %%
data_path = edi.download_data('pd-neut-cwl_lbco-hrpt-hrpt-data', destination='data')
project.experiments.add_from_data_path(data_path=data_path, **settings)
experiment = project.experiments['hrpt_measured']

# %% [markdown]
# <a id="step-07"></a>7. Set the wavelength to 1.494 Å, the value of the measured case. The app gives a new experiment a 2θ offset of 0 and starting peak widths: `_instrument_profile.broad_gauss_u` 0.1, `_instrument_profile.broad_gauss_v` −0.1, `_instrument_profile.broad_gauss_w` 0.1 and the Lorentzian terms 0. In Python and on the command line the new experiment lacks them, and edi cannot calculate peaks without them, so set the same values here.

# %%
experiment.instrument.setup_wavelength = 1.494
# The 2θ offset and starting peak widths the app gives a new experiment
experiment.instrument.calib_twotheta_offset = 0
experiment.instrument_profile.broad_gauss_u = 0.1
experiment.instrument_profile.broad_gauss_v = -0.1
experiment.instrument_profile.broad_gauss_w = 0.1
experiment.instrument_profile.broad_lorentz_x = 0
experiment.instrument_profile.broad_lorentz_y = 0
experiment.peak_profile.cutoff_widths = 8
print(experiment.instrument.setup_wavelength)

# %% [markdown]
# <a id="step-08"></a>8. Link the LBCO structure at a scale of 9. The app links **lbco** to the new experiment by itself, at a scale of 2.8281. In Python and on the command line you add the link. The scale sets the height of the calculated pattern.

# %%
experiment.linked_structures.create(structure_id='lbco', scale=9)

# %% [markdown]
# <a id="step-09"></a>9. Calculate and inspect the measured and calculated patterns. The tallest measured peak is at 39.5° with 3532 counts. The calculated peak next to it is at 38.95°, about 5100 high (about 5300 in the app, which adds a background), so the calculated pattern is still too tall and about 0.5° too low in 2θ. Lesson 3.3 fits these differences. In a Python notebook the chart needs a front end that shows HTML output, such as JupyterLab; without one you see only the `View(html=…)` text.

# %%
project.calculate()
data = experiment.data
two_theta = list(data.two_theta)
meas, calc = list(data.intensity_meas), list(data.intensity_calc)
i, j = meas.index(max(meas)), calc.index(max(calc))
print(f'Tallest measured point: {two_theta[i]}°, {meas[i]:.0f}')
print(f'Tallest calculated point: {two_theta[j]}°, {calc[j]:.0f}')
project.display.pattern('hrpt_measured')

# %% [markdown]
# ## Result
#
# - The measured data of `hrpt_measured` have 3098 points from 10.0° to 164.85° in 2θ. The project still holds `hrpt`, the simulation without measured data.
# - The wavelength of `hrpt_measured` is 1.494 Å, the value `_instrument.setup_wavelength 1.494` of the measured case (`pd-neut-cwl_lbco-hrpt/experiments/hrpt.edi`).
# - The tallest measured point is at 39.5° (3532 counts); the tallest calculated point is at 38.95° (about 5131 counts; in the app about 5300, with the background it adds).

# %% [markdown]
# ## Next
#
# [3.2. Background and excluded regions](https://easydiffraction.org/python/tutorials/lessons/3.2/)
