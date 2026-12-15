"""5.9. Fit two arms of the Ho₂BaNiO₅ star."""
# %% [markdown]
# # 5.9. Fit two arms of the Ho₂BaNiO₅ star
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.9/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.9/)
#
# **Before this** [5.7. Fit by symmetry modes](https://easydiffraction.org/python/tutorials/lessons/5.7/), [5.8. Fit CeB₆ with two propagation vectors](https://easydiffraction.org/python/tutorials/lessons/5.8/)
#
# ## What you will learn
#
# - Read two arms of one propagation-vector star.
# - Fit six magnetic mode amplitudes against one neutron powder pattern.
# - Hold the amplitudes of one arm at zero and judge the change in the residual.

# %% [markdown]
# ## Starting state
#
# Use FullProf's measured D1B Ho₂BaNiO₅ pattern and its starting Fourier coefficients converted to magnetic mode amplitudes.
#
# - Case `pd-neut-cwl_ho2banio5-d1b`: `project.edi`, `analysis/analysis.edi`, `experiments/pattern.edi`, `structures/Ho2BaNiO5_14_80.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Ho₂BaNiO₅ example and select its magnetic structure.

# %%
path = edi.download_data('pd-neut-cwl_ho2banio5-d1b', destination='data')
project = edi.Project.load(path)
structure = project.structures['Ho2BaNiO5_14_80']

# %% [markdown]
# <a id="step-02"></a>2. Read the two arms and their symmetry modes. Both arms fit into a 2a × b × 2c magnetic cell, with magnetic space group P_a2_1/c (BNS 14.80).

# %%
print('BNS:', structure.space_group_magn['number_bns'])
print('k₁:', structure.parent_propagation_vector['k1'].kxkykz)
print('k₂:', structure.parent_propagation_vector['k2'].kxkykz)

def magnetic_amplitudes(model):
    return [
        parameter
        for parameter in model.parameters
        if (parameter.name, parameter.units) == ('value', 'bohr_magnetons')
    ]

amplitudes = magnetic_amplitudes(structure)
print(f'{len(amplitudes)} magnetic amplitudes')

# %% [markdown]
# <a id="step-03"></a>3. Fit both arms. Ho mode 3 fits to about 25.45 μB in the normalized mode basis. FullProf gives 25.51(21) μB in the same basis. The corresponding Ho moment component along c is about 9 μB.

# %%
fit_two = project.analysis.fit()
print(f'Two arms: Rwp {100 * fit_two.rwp:.2f}%')
print(f'Ho mode 3: {amplitudes[2].value:.2f} μB')
project.display.fit.results()

# %% [markdown]
# <a id="step-04"></a>4. Set the two b-component amplitudes to zero and hold them. The site moments follow the amplitudes. Both b components are zero, leaving only the ac-plane order from the other arm in the same supercell.

# %%
amplitudes[0].free = False
amplitudes[0].value = 0
amplitudes[3].free = False
amplitudes[3].value = 0
print(f'Ho My: {structure.atom_site_moment["HO"].crystalaxis_y.value:.0f} μB')
print(f'Ni My: {structure.atom_site_moment["NI"].crystalaxis_y.value:.0f} μB')

# %% [markdown]
# <a id="step-05"></a>5. Refit and compare the residuals. The difference in Rwp is too small to establish the b components from this pattern. The converted FullProf uncertainties for both b-component amplitudes also include zero.

# %%
fit_one = project.analysis.fit()
print(f'One arm: Rwp {100 * fit_one.rwp:.2f}%')
project.display.pattern('pattern')

# %% [markdown]
# ## Result
#
# - The two-arm fit uses six magnetic mode amplitudes and gives Rwp about 5.49%, against FullProf's 5.52%.
# - Setting Ho mode 1 and Ni mode 4 to zero leaves the other arm and gives Rwp about 5.49% again.

# %% [markdown]
# ## Next
#
# [5.10. Refine four patterns for a W-type hexaferrite](https://easydiffraction.org/python/tutorials/lessons/5.10/)
