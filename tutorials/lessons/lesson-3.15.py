"""3.15. Instrument from a standard."""
# %% [markdown]
# # 3.15. Instrument from a standard
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.15/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.15/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Part 1, for instrument scientists: fit the instrument on a standard with its cell fixed, and export it as an instrument file.
# - Part 2, for users, is lesson 3.17, which starts from the provided file.

# %% [markdown]
# ## Starting state
#
# The CeO₂ size-strain round robin measured in Le Mans with the Cu Kα doublet. The example holds its annealed standard, whose lines are as narrow as the instrument makes them, and its nanocrystalline sample. This lesson uses the standard. Lesson 3.17, Part 2, fits the sample with the instrument file this lesson exports.
#
# - Case `pd-xray-cwl_ceo2-round-robin`: `analysis/analysis.edi`, `experiments/sample.edi`, `experiments/standard.edi`, `project.edi`, `structures/annealed.edi`, `structures/broadened.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Part 1, for instrument scientists: open the CeO₂ example with its standard. An instrument scientist does this part once per instrument configuration and gives the instrument file to the users. A standard's cell is known, so it is fixed, never fitted. With a certified standard, fix the value on its certificate: for NIST SRM 674b ceria, a = 5.41153 (30) Å (certificate, Table 3). The round robin's annealed ceria is not a certified standard, and its paper gives only a ≈ 5.41 Å, so this lesson assumes the SRM 674b value for it, an approximation. With the known Cu Kα1 and Kα2 wavelengths, the zero shift and the sample displacement carry the angle calibration. At a synchrotron or a constant-wavelength neutron source, fit the wavelength against the fixed cell instead.

# %%
path = edi.download_data('pd-xray-cwl_ceo2-round-robin', destination='data')
project = edi.Project.load(path)
standard = project.experiments['standard']


# %% [markdown]
# <a id="step-02"></a>2. Fit the standard's instrument terms. The fit varies 14 parameters of the standard.

# %%
# Fit the first experiment, the standard, alone
project.analysis.fitting_mode = 'single'
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-03"></a>3. Check that the standard is fitted well. Export the instrument only from a fit this good. A residual that rises and falls at each peak means a width, the asymmetry or the angle calibration is still wrong, and the file would pass that error to every sample.

# %%
project.display.pattern('standard')

# %% [markdown]
# <a id="step-04"></a>4. Export the standard's instrument as an instrument file. The file holds the fitted U, V, W, X, Y and asymmetry, the two wavelengths with their ratio and the monochromator. The zero shift and the displacement stay out of it, as FullProf keeps them with each sample.

# %%
standard.save_instrument_file('lemans.irf')
print(open('lemans.irf', encoding='utf-8').read())


# %% [markdown]
# ## Result
#
# - Part 1, the standard: **Success**, 14 free parameters, reduced χ² 4.65, Rwp 9.2 %.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters and points match exactly.

# %% [markdown]
# ## Next
#
# [3.17. A sample with an instrument file](https://easydiffraction.org/python/tutorials/lessons/3.17/)
