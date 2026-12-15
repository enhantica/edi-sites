"""2.5. Your own ties and equations."""
# %% [markdown]
# # 2.5. Your own ties and equations
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/2.5/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/2.5/)
#
# **Before this** [2.3. Atom positions and occupancies](https://easydiffraction.org/python/tutorials/lessons/2.3/)
#
# ## What you will learn
#
# - Give a parameter an alias.
# - Set a user constraint.
# - Check complementary occupancies.
# - Check the total occupancy when seven species share one site.

# %% [markdown]
# ## Starting state
#
# The LiNiO₂ example measured on ECHIDNA, ready to fit. Step 1 removes its constraint 3 and the alias occ_Ni1, which the lesson then writes again. The alias occ_Li1 stays, because other constraints use it. Downloads from the collection: pd-neut-cwl_lmo-echidna, 39 kB. Then open the P02.1 example to check seven fixed occupancies that share one site.
#
# - Case `pd-neut-cwl_lmo-echidna`: `analysis/analysis.edi`, `experiments/echidna.edi`, `project.edi`, `structures/lmo.edi`
# - Case `pd-xray-cwl_lam7o3-p021`: `analysis/analysis.edi`, `experiments/p021.edi`, `project.edi`, `structures/lam7o3.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the example and remove constraint 3 and the occ_Ni1 alias. The example already holds the equation this lesson builds, constraint 3 `occ_Ni1 = 1 - occ_Li1`, and the alias occ_Ni1 it uses. Removing both sets up the exercise. Keep occ_Li1: constraints 4 and 5 use it.

# %%
path = edi.download_data('pd-neut-cwl_lmo-echidna', destination='data')
project = edi.Project.load(path)
structure = project.structures['lmo']
# The lesson's copy has no constraint 3 and no occ_Ni1 alias.
project.analysis.constraints.remove('3')
project.analysis.aliases.remove('occ_Ni1')

# %% [markdown]
# <a id="step-02"></a>2. Find the sites that Li and Ni share. Ni1 and Li1 share Wyckoff position b at z = 0.5, and Li2 and Ni2 share position a at z = 0. Each pair is one site that Li and Ni mix on, so its two occupancies add to 1. Only the occupancy of Li1 is free.

# %%
for site_id in ('Ni1', 'Li1', 'Li2', 'Ni2'):
    site = structure.atom_sites[site_id]
    print(site.id, site.wyckoff_letter, site.fract_z.value, site.occupancy)

# %% [markdown]
# <a id="step-03"></a>3. Find the existing occ_Li1 alias. An alias is a short name for a parameter: occ_Li1 names the occupancy of Li1. Constraints are written with aliases.

# %%
alias = project.analysis.aliases['occ_Li1']
print(alias.id, '->', alias.parameter_unique_name)

# %% [markdown]
# <a id="step-04"></a>4. Add the occ_Ni1 alias. occ_Ni1 names the occupancy of Ni1.

# %%
project.analysis.aliases.create(id='occ_Ni1', param=structure.atom_sites['Ni1'].occupancy)

# %% [markdown]
# <a id="step-05"></a>5. Enter the equation occ_Ni1 = 1 - occ_Li1. Ni fills what Li leaves of the site. Constraints 1 and 2 tie B iso values. Constraints 4 and 5 set the a site from Li1: Li2 takes 1 - occ_Li1 and Ni2 takes occ_Li1. With constraint 3, the free occupancy of Li1 sets all four occupancies.

# %%
project.analysis.constraints.create(id='3', expression='occ_Ni1 = 1 - occ_Li1')
# The view needs a notebook with an internet connection, as in lesson 1.1, step 2.
project.display.constraints()

# %% [markdown]
# <a id="step-06"></a>6. Run the prepared fit. Every interface fits the same 24 free parameters and reaches reduced χ² 2.39, down from 82.54. The remaining weighted residuals are larger than the measurement uncertainties predict.

# %%
project.analysis.fit()
project.display.fit.results()

# %% [markdown]
# <a id="step-07"></a>7. Check the sum of the paired occupancies. Ni1 is 0.0149 and Li1 0.9851: they add to 1.0000, as constraint 3 asks.

# %%
ni1 = structure.atom_sites['Ni1'].occupancy.value
li1 = structure.atom_sites['Li1'].occupancy.value
print(f'Ni1 {ni1:.4f} + Li1 {li1:.4f} = {ni1 + li1:.4f}')

# %% [markdown]
# <a id="step-08"></a>8. Open the LaM₇O₃ example measured at P02.1. This perovskite model places seven metal cations on its B site. The example uses fixed fractions from the composition. In the App, on **Project → Main**, search **Examples** for `pd-xray-cwl_lam7o3-p021`.

# %%
p021_path = edi.download_data('pd-xray-cwl_lam7o3-p021', destination='data')
p021 = edi.Project.load(p021_path)

# %% [markdown]
# <a id="step-09"></a>9. Identify the seven species that share the same position. Check the species and fractional coordinates in the `atom_site` table. All seven rows share Wyckoff letter a and coordinates (0, 0, 0). In the App, open **Structure → Main → Atom sites** and read the Ti through Cu rows.

# %%
sites = p021.structures['lam7o3'].atom_sites
cations = [sites[symbol] for symbol in ('Ti', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu')]
for site in cations:
    position = (site.fract_x.value, site.fract_y.value, site.fract_z.value)
    print(site.type_symbol, position, f'{site.occupancy.value:.5f}', 'free:', site.occupancy.free)

# %% [markdown]
# <a id="step-10"></a>10. Check the total occupancy of the shared site. Each occupancy is fixed at 0.14286. Their sum is 1.00002 because the file rounds 1/7 to five decimal places. The model represents one full site. The fractions set its population and stay fixed during a fit.

# %%
total = sum(site.occupancy.value for site in cations)
print(f'{len(cations)} species, total occupancy {total:.5f}')

# %% [markdown]
# ## Result
#
# - Every interface: reduced χ² 2.39, with the Ni1 occupancy 0.0149(19) and the Li1 occupancy 0.9851(19), which add to 1.0000.
# - Saved by the command line fit: `Ni1 Ni 0 0 0.5 b 3 0.0149(19) 1.47(12) Biso` and `Li1 Li 0 0 0.5 b 3 0.9851(19) 1.47(12) Biso`.
# - Accept reduced χ² within ±0.01 and each occupancy within ±0.0001 of the values above; the two occupancies add to 1.0000 exactly.
# - For LaM₇O₃, the `atom_site` rows for Ti, Cr, Mn, Fe, Co, Ni and Cu all give (0, 0, 0), Wyckoff a. There are seven fixed occupancies of 0.14286 and their total is within 0.00005 of 1.

# %% [markdown]
# ## Next
#
# [3.1. Load powder data and set the experiment](https://easydiffraction.org/python/tutorials/lessons/3.1/)
