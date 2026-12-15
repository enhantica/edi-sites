"""3.2. Background and excluded regions."""
# %% [markdown]
# # 3.2. Background and excluded regions
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.2/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.2/)
#
# **Before this** [3.1. Load powder data and set the experiment](https://easydiffraction.org/python/tutorials/lessons/3.1/)
#
# ## What you will learn
#
# - Place manual background points.
# - Exclude selected 2θ intervals.
# - Recognise which observations are omitted.

# %% [markdown]
# ## Starting state
#
# Start from a new empty project. The lesson loads the LBCO structure (pd-neut-cwl_lbco-hrpt-lbco) and the measured HRPT data (pd-neut-cwl_lbco-hrpt-hrpt-data) from the collection, so the background and the excluded regions are entered from scratch.
#

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Create a new empty project.

# %%
project = edi.Project(name='lbco_hrpt')

# %% [markdown]
# <a id="step-02"></a>2. Load the LBCO structure from the web.

# %%
path = edi.download_data('pd-neut-cwl_lbco-hrpt-lbco', destination='data')
project.structures.add_from_edi_path(path)

# %% [markdown]
# <a id="step-03"></a>3. Create a powder experiment named hrpt. In the app the new experiment appears when you click Create. In Python the settings are collected first, and `hrpt` is created with its data at step 4. On the command line the experiment is a new file in `experiments/`.

# %%
# The type is given when the experiment is created with its data, so collect it first.
settings = {
    'name': 'hrpt',
    'sample_form': 'powder',
    'beam_mode': 'constant wavelength',
    'radiation_probe': 'neutron',
    'scattering_type': 'bragg',
}

# %% [markdown]
# <a id="step-04"></a>4. Load the measured HRPT data from the web. In Python this step creates `hrpt`. The data have 3098 points, from 10° to 164.85° in 2θ.

# %%
data_path = edi.download_data('pd-neut-cwl_lbco-hrpt-hrpt-data', destination='data')
project.experiments.add_from_data_path(data_path=data_path, **settings)
experiment = project.experiments['hrpt']

# %% [markdown]
# <a id="step-05"></a>5. Set the wavelength to 1.494 Å. The app gives a new experiment a 2θ offset of 0 and starting peak widths: `_instrument_profile.broad_gauss_u` 0.1, `_instrument_profile.broad_gauss_v` −0.1, `_instrument_profile.broad_gauss_w` 0.1 and the Lorentzian terms 0. In Python and on the command line the new experiment lacks them, and edi cannot calculate the pattern without them, so set the same values here.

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

# %% [markdown]
# <a id="step-06"></a>6. Link lbco at a scale of 9. The app links `lbco` to the new experiment by itself, at a scale of 2.8281. In Python and on the command line you add the link. The link and its scale are needed to calculate the pattern.

# %%
experiment.linked_structures.create(structure_id='lbco', scale=9)

# %% [markdown]
# <a id="step-07"></a>7. Choose the line-segment background.

# %%
experiment.background.type = 'line-segment'

# %% [markdown]
# <a id="step-08"></a>8. Add a background point at 10° with 160 counts. The experiment has no background point yet, so you create this one, in the app, in Python and on the command line alike.

# %%
experiment.background.create(position=10, intensity=160)

# %% [markdown]
# <a id="step-09"></a>9. Add a background point at 30° with 160 counts.

# %%
experiment.background.create(position=30, intensity=160)

# %% [markdown]
# <a id="step-10"></a>10. Add a background point at 50° with 160 counts.

# %%
experiment.background.create(position=50, intensity=160)

# %% [markdown]
# <a id="step-11"></a>11. Add a background point at 110° with 160 counts.

# %%
experiment.background.create(position=110, intensity=160)

# %% [markdown]
# <a id="step-12"></a>12. Add a background point at 165° with 160 counts.

# %%
experiment.background.create(position=165, intensity=160)

# %% [markdown]
# <a id="step-13"></a>13. Exclude the region from 0° to 12° in 2θ. The data start at 10°, so this region leaves out the 41 measured points from 10° to 12°. Here they are left out to show what an exclusion does. In your own data, exclude a range the model cannot describe, such as a peak from the sample holder.

# %%
experiment.excluded_regions.create(start=0, end=12)

# %% [markdown]
# <a id="step-14"></a>14. Exclude the region from 165° to 180° in 2θ. The data end at 164.85°, so this region holds no measured point. The supplied HRPT example sets the same region.

# %%
experiment.excluded_regions.create(start=165, end=180)

# %% [markdown]
# <a id="step-15"></a>15. Calculate the pattern and inspect the measured range and the background. The chart shows the measured points and the background, a flat line at 160 counts through the five points. At 20°, away from any peak, the calculated intensity is 160: the background alone. In a Python notebook the chart needs a front end that shows HTML output, such as JupyterLab; without one you see only the `View(html=…)` text.

# %%
project.calculate()
two_theta = list(experiment.data.two_theta)
print(f'{len(two_theta)} points from {min(two_theta)}° to {max(two_theta)}°')
at_20 = two_theta.index(20)
print(f'At 20°: background {experiment.data.intensity_bkg[at_20]:.1f}, calculated {experiment.data.intensity_calc[at_20]:.1f}')
project.display.pattern('hrpt')

# %% [markdown]
# <a id="step-16"></a>16. Count the measured points in the excluded regions. 41 of the 3098 points, from 10° to 12°, fall in the first region and none in the second, so a fit uses the other 3057 points.

# %%
excluded = [
    x for x in two_theta if any(start <= x <= end for start, end in experiment.excluded_regions)
]
print(f'{len(excluded)} of {len(two_theta)} points fall in an excluded region, from {min(excluded)}° to {max(excluded)}°')
print(f'A fit uses the other {len(two_theta) - len(excluded)} points')

# %% [markdown]
# ## Result
#
# - The background of `hrpt` has five points, at 10°, 30°, 50°, 110° and 165° in 2θ, each at 160 counts. The calculated intensity at 20° is 160, the background alone.
# - The excluded regions are 0° to 12° and 165° to 180°. The first holds the 41 measured points from 10° to 12°, so a fit uses 3057 of the 3098 points. The second lies above the last point, at 164.85°, and holds none.

# %% [markdown]
# ## Next
#
# [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
