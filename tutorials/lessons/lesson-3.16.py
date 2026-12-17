"""3.16. Crystallite size and strain."""
# %% [markdown]
# # 3.16. Crystallite size and strain
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.16/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.16/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Choose a size and a strain model per phase.
# - Tell isotropic from anisotropic strain by the fit.
# - Fit a crystallite shape and read the sizes each reflection sees.
# - Recognise size and strain that the data cannot separate.

# %% [markdown]
# ## Starting state
#
# The LaMnO₃ example measured on 3T2, FullProf's `lamn_str` example started at the values of FullProf's fit: Isotropic size and Stephens strain with S040 free.
#
# - Case `pd-neut-cwl_lamn-3t2`: `analysis/analysis.edi`, `experiments/pattern.edi`, `project.edi`, `structures/LaMnO3.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LaMnO₃ example. The project is FullProf's `lamn_str` example: LaMnO₃ (Pbnm) on 3T2, started at the values of FullProf's fit, with 27 free parameters.

# %%
path = edi.download_data('pd-neut-cwl_lamn-3t2', destination='data')
project = edi.Project.load(path)
experiment = project.experiments['pattern']
broadening = experiment.microstructure['LaMnO3']

# %% [markdown]
# <a id="step-02"></a>2. Read the size and strain models. Each phase linked to an experiment has its own size and strain. Here the size model is Isotropic, its Lorentzian size 0.033741° (FullProf's Y), and the strain model is Stephens with S040 free at 1656.

# %%
print('size model:', broadening.size_model)
print('strain model:', broadening.strain_model)
print(broadening.size_lorentz)

# %% [markdown]
# <a id="step-03"></a>3. Choose the Isotropic strain model and free its Lorentzian term. The Isotropic strain model has a Gaussian and a Lorentzian term; the Lorentzian one is now free, beside the Lorentzian size.

# %%
broadening.strain_model = 'isotropic'
broadening.strain_lorentz.free = True

# %% [markdown]
# <a id="step-04"></a>4. Fit with isotropic size and strain. The fit ends at reduced χ² 2.54 and Rwp 6.33 %, higher than the Stephens model it replaced, and the Lorentzian strain comes out negative, -0.0188(94)°. A width term below zero means the model is wrong, not the sample: the strain is not the same along every direction.

# %%
result = project.analysis.fit()
project.display.fit.results()
project.display.pattern('pattern')
print(f'reduced χ² {result.reduced_chi_square:.2f}, Rwp {result.rwp:.2%}')
print(broadening.size_lorentz)
print(broadening.strain_lorentz)

# %% [markdown]
# <a id="step-05"></a>5. Go back to Stephens strain and free S040. Stephens' model gives each direction its own strain through one coefficient per term the Laue class keeps; orthorhombic mmm keeps six. They start at 0, and S040 is free.

# %%
# An isotropic term must be 0 and fixed before another model of its kind is chosen
broadening.strain_lorentz = 0
broadening.strain_lorentz.free = False
broadening.strain_model = 'stephens'
for coefficient in experiment.microstructure_strain_coefficients:
    coefficient.value.free = coefficient.basis_label == 'S040'
    print(coefficient.basis_label, coefficient.value)

# %% [markdown]
# <a id="step-06"></a>6. Fit with Stephens strain. The fit ends at reduced χ² 2.48 and Rwp 6.25 %, and S040 at 1630(210), FullProf's 1634(212) in edi's units. The strain is along b.

# %%
result = project.analysis.fit()
project.display.fit.results()
project.display.pattern('pattern')
print(f'reduced χ² {result.reduced_chi_square:.2f}, Rwp {result.rwp:.2%}')
for coefficient in experiment.microstructure_strain_coefficients:
    print(coefficient.basis_label, coefficient.value)

# %% [markdown]
# <a id="step-07"></a>7. Choose an ellipsoid crystallite shape and free its lengths. The size now comes from the shape of the crystallites: an ellipsoid whose three lengths are fitted. Each reflection sees the ellipsoid along its own direction.

# %%
broadening.size_lorentz = 0
broadening.size_lorentz.free = False
broadening.size_model = 'shape'
shape = experiment.microstructure_shape['LaMnO3']
shape.shape = 'ellipsoid'
# A new shape with no size to take over starts too large to broaden; start it at 50, 80 and 120 nm along a, b and c
shape.length_1 = 50
shape.length_2 = 80
shape.length_3 = 120
shape.length_1.free = True
shape.length_2.free = True
shape.length_3.free = True

# %% [markdown]
# <a id="step-08"></a>8. Fit the crystallite shape. The fit ends at reduced χ² 2.34 and Rwp 6.07 %. The crystallite is about 155(14), 80(3) and 122(7) nm along a, b and c, shortest along b, and S040 falls to about 0 with an s.u. near 300. A crystallite short along b widens the 0k0 peaks as the strain along b did, and these data cannot tell the two apart: fix one of them, or keep the model with the lower reduced χ², and say which when you report the sizes.

# %%
result = project.analysis.fit()
project.display.fit.results()
project.display.pattern('pattern')
print(f'reduced χ² {result.reduced_chi_square:.2f}, Rwp {result.rwp:.2%}')
print(shape.length_1)
print(shape.length_2)
print(shape.length_3)
for coefficient in experiment.microstructure_strain_coefficients:
    print(coefficient.basis_label, coefficient.value)

# %% [markdown]
# <a id="step-09"></a>9. Read the sizes each reflection sees. Each reflection sees the crystallite along its own direction. For an ellipsoid LVol is three quarters of the length: 2 0 0 sees 116 nm, 0 2 0 60 nm and 0 0 2 91 nm, and a mixed reflection lies between. The crystallite is about 787 000 nm³, a sphere of the same volume 115 nm across.

# %%
sizes = experiment.apparent_sizes('LaMnO3')
# Each reflection: hkl, d in Å, LVol and LArea in nm, the apparent strain in 10⁻⁶
for i in range(8):
    print(sizes['index_h'][i], sizes['index_k'][i], sizes['index_l'][i],
          round(sizes['d_spacing'][i], 3), round(sizes['size_lvol'][i], 1),
          round(sizes['size_larea'][i], 1), round(sizes['strain'][i]))
for name, (value, uncertainty) in experiment.crystallite('LaMnO3').items():
    print(name, value, uncertainty)

# %% [markdown]
# ## Result
#
# - Isotropic size and strain: **Success**, reduced χ² 2.54, Rwp 6.33 %, Lorentzian strain -0.0188(94)°.
# - Stephens strain: **Success**, reduced χ² 2.48, Rwp 6.25 %, S040 1630(210).
# - Ellipsoid shape: **Success**, reduced χ² 2.34, Rwp 6.07 %, lengths 155(14), 79.7(33) and 121.9(74) nm along a, b and c; S040 about 0 with an s.u. near 300.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [4.1. Load reflections and set the experiment](https://easydiffraction.org/python/tutorials/lessons/4.1/)
