"""2.4. Displacement parameters."""
# %% [markdown]
# # 2.4. Displacement parameters
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/2.4/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/2.4/)
#
# **Before this** [2.3. Atom positions and occupancies](https://easydiffraction.org/python/tutorials/lessons/2.3/)
#
# ## What you will learn
#
# - Read isotropic and anisotropic atomic displacement parameters (ADPs).
# - Recognise B and U conventions.
# - Identify a tensor component tied by symmetry.

# %% [markdown]
# ## Starting state
#
# The Y₂O₃ example measured on SPODI, with its displacement types and free parameters set. Python and the command line also download the LBCO calculation example, whose La site is the isotropic comparison. Downloads from the collection: pd-neut-cwl_y2o3-spodi, 18 kB; pd-neut-cwl_lbco_simulation, 1.6 kB.
#
# - Case `pd-neut-cwl_y2o3-spodi`: `analysis/analysis.edi`, `experiments/spodi.edi`, `project.edi`, `structures/y2o3.edi`
# - Case `pd-neut-cwl_lbco_simulation`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Y₂O₃ example.

# %%
path = edi.download_data('pd-neut-cwl_y2o3-spodi', destination='data')
project = edi.Project.load(path)
structure = project.structures['y2o3']
# The view needs a notebook with an internet connection, as in lesson 1.1, step 2.
project.display.structure('y2o3')

# %% [markdown]
# <a id="step-02"></a>2. Identify a site's ADP type. The ADP type of Y2 is beta: its displacement is anisotropic, given by the six components of a tensor β instead of one B iso value.

# %%
structure.atom_sites['Y2'].adp_type

# %% [markdown]
# <a id="step-03"></a>3. Inspect its tensor. The components are 11, 22, 33, 12, 13 and 23. On the site of Y2 the symmetry ties them: 22 and 33 equal 11, and 13 and 23 equal 12. Only 11 and 12 are independent.

# %%
tensor = structure.atom_site_aniso['Y2']
print(tensor.adp_11)
print(tensor.adp_22)
print(tensor.adp_33)
print(tensor.adp_12)
print(tensor.adp_13)
print(tensor.adp_23)

# %% [markdown]
# <a id="step-04"></a>4. Locate a linked or fixed tensor component. A component held by symmetry follows another one and cannot be fitted. `free: False` alone does not show this: a component can also be fixed by choice.

# %%
def show_constraint(name, component):
    print(name, 'free:', component.free, 'held by symmetry:', component.symmetry_constrained)

show_constraint('adp_11', tensor.adp_11)
show_constraint('adp_22', tensor.adp_22)
show_constraint('adp_33', tensor.adp_33)
show_constraint('adp_12', tensor.adp_12)
show_constraint('adp_13', tensor.adp_13)
show_constraint('adp_23', tensor.adp_23)

# %% [markdown]
# <a id="step-05"></a>5. Compare with an isotropic site in LBCO. La is isotropic: its **Biso** value is 0.5 Å². Y2 in **beta** has a tensor and no **Iso/eq** value in the app. Changing Y2 to **Biso** converts the tensor to one scalar, about 0.4998 Å². Restore the original beta tensor before fitting. Python and the terminal use a separate in-memory project for this comparison.

# %%
control_path = edi.download_data('pd-neut-cwl_lbco_simulation', destination='data')
control = edi.Project.load(control_path)
la = control.structures['lbco'].atom_sites['La']
print(f'La: {la.adp_type}, {la.adp_iso.value:.4f} Å²')

trial = edi.Project.load(path)
y2 = trial.structures['y2o3'].atom_sites['Y2']
y2.adp_type = 'Biso'
print(f'Y2: {y2.adp_type}, {y2.adp_iso.value:.4f} Å²')
y2.adp_type = 'beta'


# %% [markdown]
# <a id="step-06"></a>6. Run the prepared Y₂O₃ fit.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-07"></a>7. Check a fitted tensor entry. β11 = 0.00070(14) and β12 = -0.00009(18) are fitted. β22 and β33 equal β11, and β13 and β23 equal β12, to every digit before rounding. A tied component has no separately fitted uncertainty. In the saved tensor row, compare the groups of numbers within the precision shown.

# %%
def show_result(name, component):
    kind = 'held by symmetry' if component.symmetry_constrained else 'fitted'
    print(name, component, f'{component.value:.12f}', kind)

show_result('adp_11', tensor.adp_11)
show_result('adp_22', tensor.adp_22)
show_result('adp_33', tensor.adp_33)
show_result('adp_12', tensor.adp_12)
show_result('adp_13', tensor.adp_13)
show_result('adp_23', tensor.adp_23)

# %% [markdown]
# ## Result
#
# - Y2 has fitted values β11 = 0.00070(14) and β12 = −0.00009(18). The 22 and 33 components follow 11, and the 13 and 23 components follow 12.
# - Accept reduced χ² within ±0.01 and β11 and β12 within ±0.00001 of the values above; the tied components equal the ones they follow exactly.

# %% [markdown]
# ## Next
#
# [2.5. Your own ties and equations](https://easydiffraction.org/python/tutorials/lessons/2.5/)
