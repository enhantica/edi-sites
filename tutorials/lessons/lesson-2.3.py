"""2.3. Atom positions and occupancies."""
# %% [markdown]
# # 2.3. Atom positions and occupancies
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/2.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/2.3/)
#
# **Before this** [2.1. Build a structure by hand](https://easydiffraction.org/python/tutorials/lessons/2.1/), [2.2. Load from CIF and check it against the hand-built model](https://easydiffraction.org/python/tutorials/lessons/2.2/)
#
# ## What you will learn
#
# - Read fractional coordinates and Wyckoff positions.
# - Recognise symmetry-fixed coordinates and mixed-site occupancies.
# - Fit only supported site quantities.

# %% [markdown]
# ## Starting state
#
# The Co₂SiO₄ example measured on D20, for the atom positions and the oxygen occupancies. Python and the command line also download the LBCO calculation example, to show a site that two elements share. Downloads from the collection: pd-neut-cwl_cosio-d20, 14 kB; pd-neut-cwl_lbco_simulation, 1.6 kB.
#
# - Case `pd-neut-cwl_cosio-d20`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/cosio.edi`
# - Case `pd-neut-cwl_lbco_simulation`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the Co₂SiO₄ example.

# %%
path = edi.download_data('pd-neut-cwl_cosio-d20', destination='data')
project = edi.Project.load(path)
structure = project.structures['cosio']
# The view needs a notebook with an internet connection, as in lesson 1.1, step 2.
project.display.structure('cosio')

# %% [markdown]
# <a id="step-02"></a>2. Locate an independent oxygen coordinate. Nothing in the symmetry fixes the x of O1, so it can take any value. Whether a fit may change it is a separate setting: its free flag, shown as `free=True` in Python and as brackets after the value in the file.

# %%
o1 = structure.atom_sites['O1']
o1.fract_x

# %% [markdown]
# <a id="step-03"></a>3. Locate a coordinate held by symmetry. O1 sits on Wyckoff position c, on a mirror plane, which holds its y at 0.25. A coordinate held by symmetry cannot be fitted, even when marked free.

# %%
print(o1.fract_y, 'held by symmetry:', o1.fract_y.symmetry_constrained)

# %% [markdown]
# <a id="step-04"></a>4. Inspect the oxygen occupancies. An occupancy is the fraction of the site that the atom fills. O1, O2 and O3 start at 1, full sites, and are free for the fit.

# %%
start = {}
for site_id in ('O1', 'O2', 'O3'):
    start[site_id] = structure.atom_sites[site_id].occupancy.value
    print(site_id, structure.atom_sites[site_id].occupancy)

# %% [markdown]
# <a id="step-05"></a>5. Compare with a shared site: La and Ba in LBCO. In the LBCO example of lessons 1.2 and 2.1, La and Ba have two rows on one position: Wyckoff a at 0, 0, 0. Each has occupancy 0.5, and together they fill the site. Co₂SiO₄ has no shared site.

# %%
# The LBCO example opens as a second project; project stays Co₂SiO₄.
control_path = edi.download_data('pd-neut-cwl_lbco_simulation', destination='data')
control = edi.Project.load(control_path)
print('site  x  y  z  occupancy')
for site in control.structures['lbco'].atom_sites:
    if site.wyckoff_letter == 'a':
        print(site.id, site.fract_x.value, site.fract_y.value, site.fract_z.value,
              site.occupancy.value)

# %% [markdown]
# <a id="step-06"></a>6. Back on Co₂SiO₄, check what the fit may change. Co₂SiO₄ stayed open and unchanged while you read the LBCO example, so the fit starts from it. The fit may change the x, z and occupancy of O1, never its y, which the symmetry holds. The Co and Si occupancies stay fixed at 1, so the scale has a reference and the oxygen occupancies can be fitted.

# %%
# project is still Co₂SiO₄, with O1 as in step 2.
print(project.structures.names, o1.fract_x, o1.occupancy)

# %% [markdown]
# <a id="step-07"></a>7. Run the prepared fit. The fit ends with reduced χ² 4.45, down from 464.20. Reduced χ² is the sum of the squared residuals, each divided by the squared uncertainty of its observation, divided by the degrees of freedom (observations minus free parameters). A value near 1 means the misfit is as large as the uncertainties predict. A value above 1, as here, means the model still misses features larger than the noise. A value below 1 can mean the uncertainties are overestimated, so reduced χ² alone does not rank models.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-08"></a>8. Compare the fitted oxygen occupancies. The occupancies of O1, O2 and O3 are now 0.916, 0.959 and 0.954, each a little below the starting 1. The y of O1 and O2 still reads 0.25: the symmetry holds it during the fit.

# %%
for site_id in ('O1', 'O2', 'O3'):
    site = structure.atom_sites[site_id]
    print(f'{site_id} occupancy {start[site_id]} -> {site.occupancy}, y {site.fract_y.value:.4f}')

# %% [markdown]
# ## Result
#
# - The fit ends at reduced χ² 4.45. The fitted oxygen occupancies are O1 0.916(14), O2 0.959(14) and O3 0.954(12); the y of O1 and O2 stays at 0.25.
# - The saved oxygen rows: `O1 O 0.09106(30) 0.25 0.77149(65) c 4 0.916(14) 0.461(79) Biso`, `O2 O 0.44815(26) 0.25 0.21688(68) c 4 0.959(14) 0.663(81) Biso`, `O3 O 0.16357(23) 0.03154(33) 0.28012(49) d 8 0.954(12) 0.846(62) Biso`.
# - Accept reduced χ² within ±0.01 and each occupancy within ±0.001 of the values above; Wyckoff letters, multiplicities and the fixed y of O1 and O2 match exactly.

# %% [markdown]
# ## Next
#
# [2.4. Displacement parameters](https://easydiffraction.org/python/tutorials/lessons/2.4/)
