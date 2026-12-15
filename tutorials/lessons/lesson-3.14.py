"""3.14. Ikeda-Carpenter profile."""
# %% [markdown]
# # 3.14. Ikeda-Carpenter profile
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.14/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.14/)
#
# **Before this** [3.8. Time-of-flight data](https://easydiffraction.org/python/tutorials/lessons/3.8/)
#
# ## What you will learn
#
# - Change the peak profile of a time-of-flight experiment.
# - Read the Ikeda–Carpenter pulse terms α₀, α₁, β₀ and κ.
# - Compare two profiles on the same data by Rwp.

# %% [markdown]
# ## Starting state
#
# The silicon example measured on SEPD, by time of flight, with the Jorgensen–Von Dreele profile of lesson 3.8.
#
# - Case `pd-neut-tof_si-sepd`: `analysis/analysis.edi`, `experiments/sepd.edi`, `project.edi`, `structures/si.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the silicon example.

# %%
path = edi.download_data('pd-neut-tof_si-sepd', destination='data')
project = edi.Project.load(path)
experiment = project.experiments['sepd']

# %% [markdown]
# <a id="step-02"></a>2. Change the profile to Ikeda-Carpenter. The experiment now uses `tof_ikeda_carpenter`. In the Python list, the asterisk marks it. The width terms σ and γ are shared by both profiles and keep their values.

# %%
experiment.peak_profile.function = 'tof_ikeda_carpenter'
# The profile decides which fields the peak has, so read it again after the change.
profile = experiment.instrument_profile
experiment.peak_profile.show_supported()

# %% [markdown]
# <a id="step-03"></a>3. Read the pulse terms. α₀ is 0, α₁ 0.5971 and β₀ 0.04, kept from the Jorgensen–Von Dreele fields, and κ is 0. In this profile α = 1/(α₀ + λ·α₁) and β = 1/β₀, as in FullProf's profile 13, so the kept numbers do not describe this pulse yet.

# %%
print(profile.rise_alpha_0)
print(profile.rise_alpha_1)
print(profile.decay_beta_0)
print(profile.storage_kappa)

# %% [markdown]
# <a id="step-04"></a>4. Enter FullProf's pulse terms for this instrument. These are the four pulse terms of FullProf's fit of these data with its profile 13: α₀ 0, α₁ 0.879, β₀ 21.668 and κ 75.32. They stay fixed: freed together with the widths, they trade off against σ and γ and the fit does not settle.

# %%
profile.rise_alpha_1 = 0.879
profile.decay_beta_0 = 21.668
profile.storage_kappa = 75.32
print(profile.rise_alpha_1)
print(profile.decay_beta_0)
print(profile.storage_kappa)

# %% [markdown]
# <a id="step-05"></a>5. Fix the decay term. 21 parameters are free, the same set as the Jorgensen–Von Dreele fit without its two decay terms. β₁ was fixed by the switch, as Ikeda-Carpenter has no β₁. On the command line, step 4 already fixed β₀, and β₁ is gone from the file.

# %%
profile.decay_beta_0.free = False
print(len(project.free_parameters))

# %% [markdown]
# <a id="step-06"></a>6. Run the fit and compare it with the Jorgensen-Von Dreele fit. The fit ends with a reduced χ² of 3.52 and Rwp 6.85 %, against 3.61 and 6.94 % for the Jorgensen–Von Dreele fit with 23 free parameters. FullProf finds the same order on these data.

# %%
result = project.analysis.fit()
print(f'reduced chi2 {result.reduced_chi_square:.2f}, Rwp {100 * result.rwp:.2f} %')

# %% [markdown]
# ## Result
#
# - The Ikeda–Carpenter fit ends at reduced χ² 3.52 and Rwp 6.85 % with 21 free parameters. The Jorgensen–Von Dreele fit of lesson 3.8 ends at 3.61 and 6.94 % with 23.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.15. Instrument from a standard](https://easydiffraction.org/python/tutorials/lessons/3.15/)
