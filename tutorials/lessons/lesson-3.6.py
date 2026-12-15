"""3.6. Peak profile and asymmetry."""
# %% [markdown]
# # 3.6. Peak profile and asymmetry
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.6/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.6/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
#
# ## What you will learn
#
# - Choose a powder profile from the shape of the peaks.
# - Distinguish width from asymmetry.
# - Fit Bérar–Baldinozzi terms.

# %% [markdown]
# ## Starting state
#
# The Herbertsmithite example measured on HRPT. Step 1 fixes its four asymmetry terms at 0 and fits, so the lesson starts from a baseline fit without asymmetry.
#
# - Case `pd-neut-cwl_hs-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/hs.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Herbertsmithite HRPT example, fix its asymmetry terms and fit the baseline. The example comes with A₀, B₀, A₁ and B₁ free. With them fixed at 0, the baseline fit uses 28 free parameters and ends at reduced χ² 2.27 and Rwp 5.45 %.

# %%
path = edi.download_data('pd-neut-cwl_hs-hrpt', destination='data')
project = edi.Project.load(path)
experiment = project.experiments['hrpt']
asymmetry = (
    experiment.instrument_profile.asym_bb_a0,
    experiment.instrument_profile.asym_bb_b0,
    experiment.instrument_profile.asym_bb_a1,
    experiment.instrument_profile.asym_bb_b1,
)
# Start from the fit before the asymmetry stage: everything else fitted, asymmetry fixed at 0.
for parameter in asymmetry:
    parameter.free = False
project.analysis.fit()
# The results table needs a notebook front end that shows HTML output, such as JupyterLab or VS Code,
# and a network connection, because it loads its library from the web.
project.display.fit.results()

# %% [markdown]
# <a id="step-02"></a>2. Inspect the powder profile type. The experiment uses a pseudo-Voigt profile with Bérar–Baldinozzi asymmetry. In the Python list of supported profiles, an asterisk marks this one. The lesson keeps it, since its asymmetry terms are the ones it fits.

# %%
experiment.peak_profile.show_supported()

# %% [markdown]
# <a id="step-03"></a>3. Inspect the peak widths and the peak shape. U, V and W, in deg², set the Gaussian width and how it changes with 2θ. η₀ has no unit: it is the Lorentzian share of the pseudo-Voigt shape, not a width. None of the four makes a peak asymmetric.

# %%
instrument_profile = experiment.instrument_profile
peak_profile = experiment.peak_profile
# Gaussian width terms, in deg²
for parameter in (instrument_profile.broad_gauss_u, instrument_profile.broad_gauss_v, instrument_profile.broad_gauss_w):
    print(parameter)
# Lorentzian share of the shape, no unit
print(peak_profile.mixing_eta_0)

# %% [markdown]
# <a id="step-04"></a>4. Inspect low-angle peak asymmetry. Look at the low-angle side of the peak near 40° in 2θ, from 38.5° to 39.5°: the measured points lie above the calculated curve, by 38 counts on average. In a notebook, the chart loads its plotting library from the web, so it needs a network connection and a notebook that shows HTML output, such as JupyterLab. This tail decides the profile: a symmetric shape such as pseudo-Voigt for symmetric peaks, a shape with asymmetry for a one-sided low-angle tail. The Bérar–Baldinozzi profile fits the asymmetry with four free terms; the Finger–Cox–Jephcoat profile computes it from the instrument geometry.

# %%
import numpy as np

project.display.pattern('hrpt', x_min=37.5, x_max=40.5)

def flank_residual():
    """Mean measured minus calculated intensity from 38.5 to 39.5° in 2θ."""
    data = experiment.data
    two_theta = np.asarray(data.two_theta)
    window = (two_theta >= 38.5) & (two_theta <= 39.5)
    residual = np.asarray(data.intensity_meas) - np.asarray(data.intensity_calc)
    return residual[window].mean()

print(f'Mean residual from 38.5 to 39.5°: {flank_residual():.0f} counts')

# %% [markdown]
# <a id="step-05"></a>5. Free the four asymmetry terms. A₀, B₀, A₁ and B₁ are the Bérar–Baldinozzi terms; they have no unit.

# %%
for parameter in asymmetry:
    parameter.free = True

# %% [markdown]
# <a id="step-06"></a>6. Fit the asymmetry stage. The fit now uses 32 free parameters, the 28 of the baseline and the 4 asymmetry terms. Reduced χ² falls from 2.27 to 2.15 and Rwp from 5.45 % to 5.30 %. In the asymmetry factor 1 + (A₀ F_a + B₀ F_b) / tan θ + (A₁ F_a + B₁ F_b) / tan 2θ, F_a and F_b are two odd functions of the distance from the peak centre (Bérar & Baldinozzi, J. Appl. Cryst. 26, 128, 1993). FullProf's four asymmetry terms follow a different convention, so its values cannot be copied here.

# %%
project.analysis.fit()
project.display.fit.results()
for parameter in asymmetry:
    print(parameter)

# %% [markdown]
# <a id="step-07"></a>7. Inspect the affected peak flank. The calculated peak now follows the low-angle side: the mean residual from 38.5° to 39.5° falls from 38 to 29 counts. In a notebook, the chart loads its plotting library from the web, so it needs a network connection and a notebook that shows HTML output, such as JupyterLab.

# %%
project.display.pattern('hrpt', x_min=37.5, x_max=40.5)
print(f'Mean residual from 38.5 to 39.5°: {flank_residual():.0f} counts')

# %% [markdown]
# ## Result
#
# - Baseline without asymmetry: 28 free parameters, reduced χ² 2.27, Rwp 5.45 %, mean residual 38 counts from 38.5° to 39.5°.
# - With the asymmetry terms: 32 free parameters, reduced χ² 2.15, Rwp 5.30 %, mean residual 29 counts.
# - The fitted terms, as the saved `hs/experiments/hrpt.edi` writes them: `_instrument_profile.asym_bb_a0 -0.159(27)`, `_instrument_profile.asym_bb_b0 -0.0424(44)`, `_instrument_profile.asym_bb_a1 0.009(62)` and `_instrument_profile.asym_bb_b1 0.0382(97)`.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.7. Automatic background estimate](https://easydiffraction.org/python/tutorials/lessons/3.7/)
