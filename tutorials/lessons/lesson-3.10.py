"""3.10. X-ray data."""
# %% [markdown]
# # 3.10. X-ray data
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.10/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.10/)
#
# **Before this** [3.1. Load powder data and set the experiment](https://easydiffraction.org/python/tutorials/lessons/3.1/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Read an X-ray source and its Kα doublet.
# - Trace polarization settings and their provenance.

# %% [markdown]
# ## Starting state
#
# The PbSO₄ example, which holds a neutron and a laboratory X-ray pattern. This lesson uses the X-ray one, **lab**. The LiF case listed below is a second example of the polarization settings; the steps do not need it.
#
# - Case `pd-neut-xray-cwl_pbso4-d1a-lab`: `analysis/analysis.edi`, `experiments/d1a.edi`, `experiments/lab.edi`, `project.edi`, `structures/pbso4.edi`
# - Case `pd-xray-cwl_lif_single`: `analysis/analysis.edi`, `experiments/cu_ka.edi`, `project.edi`, `structures/lif.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the PbSO₄ example and choose its X-ray pattern.

# %%
path = edi.download_data('pd-neut-xray-cwl_pbso4-d1a-lab', destination='data')
project = edi.Project.load(path)
# Leave the neutron pattern out: this lesson uses the X-ray one
project.experiments.remove('d1a')
experiment = project.experiments['lab']

# %% [markdown]
# <a id="step-02"></a>2. Inspect the probe and source. `it1992` is the table of atomic form factors from International Tables for Crystallography, Volume C (1992). `sasaki1989` is the table of anomalous dispersion corrections by Sasaki (1989).

# %%
print(experiment.experiment_type.radiation_probe)
print(experiment.experiment_type.beam_mode)
print(experiment.xray_form_factor, experiment.xray_dispersion)

# %% [markdown]
# <a id="step-03"></a>3. Inspect the two wavelengths. λ₁, 1.54056 Å, is the Cu Kα₁ line of the copper tube. λ₂, 1.5444 Å, is the Cu Kα₂ line. Each peak in the pattern is a pair of these two lines.

# %%
instrument = experiment.instrument
print(instrument.setup_wavelength)
print(instrument.setup_wavelength_2)

# %% [markdown]
# <a id="step-04"></a>4. Inspect their intensity ratio. The ratio 0.5 gives each Kα₂ line half the intensity of its Kα₁ line in the calculation. The two lines overlap, so the calculated pattern is their sum, and its peak heights do not show this ratio directly.

# %%
print(instrument.setup_wavelength_2_to_1_ratio)

# %% [markdown]
# <a id="step-05"></a>5. Inspect the polarization settings. The intensity of each reflection is multiplied by the polarization factor 1 − K + K cos²(2θ_m) cos²(2θ). K is the polarization coefficient: 0.5 here, the value for the unpolarized beam of an X-ray tube. 2θ_m is the monochromator angle, 26.5651° in 2θ. Both match the FullProf reference fit of this pattern, which gives the monochromator as cos²(2θ_m) = 0.8, so 2θ_m = 26.5651°, close to the 26.6° of a graphite monochromator for Cu Kα. This 0.5 is independent of the Kα₂ ratio of step 4.

# %%
print(instrument.setup_polarization_coefficient)
print(instrument.setup_monochromator_twotheta)

# %% [markdown]
# <a id="step-06"></a>6. Fit the prepared project. Before the fit, the residual (measured minus calculated) on the fitted points runs from about −17,700 to +13,300 counts. Excluded points have no calculated value.

# %%
import numpy as np

# The residual before the fit, measured minus calculated; excluded points have no calculation
project.calculate()
residual = np.asarray(experiment.data.intensity_meas) - np.asarray(experiment.data.intensity_calc)
print(f'residual from {np.nanmin(residual):.0f} to {np.nanmax(residual):.0f}')
result = project.analysis.fit()

# %% [markdown]
# <a id="step-07"></a>7. Read the result. After the fit the residual runs from about −960 to +990 counts and reduced χ² is 2.98. The Kα doublet is resolved only at high angle. In the rows from 100.6° to 101.2°, the calculated intensity has a maximum of 454 counts near 100.73°, from Kα₁, and a second, lower maximum of 321 counts near 101.08°, from Kα₂. The background there is about 134 counts. Each calculated value is the sum of both lines and the background, so the two maxima do not give the 0.5 ratio. In Python the charts are HTML: open the notebook in JupyterLab or another front end that shows HTML output.

# %%
project.display.fit.results()
residual = np.asarray(experiment.data.intensity_meas) - np.asarray(experiment.data.intensity_calc)
print(f'residual from {np.nanmin(residual):.0f} to {np.nanmax(residual):.0f}')
# Near 101°: the Kα1 peak at 100.7° and its Kα2 partner about 0.35° higher
print('2θ measured calculated background')
data = experiment.data
for x, m, c, b in zip(data.two_theta, data.intensity_meas, data.intensity_calc, data.intensity_bkg):
    if 100.6 <= x <= 101.2:
        print(x, f'{m:.0f} {c:.0f} {b:.0f}')
project.display.pattern('lab')
# Zoom in on the doublet near 101°
project.display.pattern('lab', x_min=100.4, x_max=101.4)

# %% [markdown]
# ## Result
#
# - The fit ends with **Success**, reduced χ² 2.98 and Rwp 8.40 %. The residual on the fitted points runs from about −960 to +990 counts, against about −17,700 to +13,300 before the fit.
# - Check the saved wavelengths in Å, intensity ratio and polarization coefficient.
# - `_instrument.setup_wavelength 1.54056` from the example's `experiments/lab.edi`.
# - `_instrument.setup_polarization_coefficient 0.5` from the example's `experiments/lab.edi`.
# - `_instrument.setup_wavelength_2 1.5444` from the example's `experiments/lab.edi`.
# - `_instrument.setup_wavelength_2_to_1_ratio 0.5` from the example's `experiments/lab.edi`.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.11. Le Bail and Pawley fitting](https://easydiffraction.org/python/tutorials/lessons/3.11/)
