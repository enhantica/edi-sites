"""5.5. Type IV."""
# %% [markdown]
# # 5.5. Type IV
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/5.5/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/5.5/)
#
# **Before this** [5.3. Choose a magnetic group](https://easydiffraction.org/python/tutorials/lessons/5.3/), [5.4. Compare candidates](https://easydiffraction.org/python/tutorials/lessons/5.4/)
#
# ## What you will learn
#
# - Read an anti-translation, a translation that also reverses the moments, and the magnetic cell setting.
# - Check symmetry-tied positions and moments.
# - Reload a Type IV model.

# %% [markdown]
# ## Starting state
#
# The catalogue case is NiO in the Type IV group C_c 2/c with a simulated D20 pattern. Its scale, Ni moment and Gaussian width W start away from the values the pattern was calculated from, and only those three are free. A constraint holds the direction of the moment, because the powder pattern hardly tells it.
#
# - Case `pd-neut-cwl_nio-d20_synthetic`: `analysis/analysis.edi`, `experiments/d20.edi`, `project.edi`, `structures/nio.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied Type IV start. The magnetic group is C_c 2/c, BNS number 15.90.

# %%
path = edi.download_data('pd-neut-cwl_nio-d20_synthetic', destination='data')
project = edi.Project.load(path)
structure = project.structures['nio']
experiment = project.experiments['d20']
group = structure.space_group_magn
print('Magnetic group:', group['name_bns'], group['number_bns'])

# %% [markdown]
# <a id="step-02"></a>2. Inspect the parent-to-magnetic cell transform. The parent group Fm-3m (number 225) describes NiO above its ordering temperature. The transform `2a,2b,2c;0,0,0` gives the supplied 8.35 Å cubic-axis supercell from the 4.175 Å parent cell. The conventional setting of the magnetic group C_c 2/c is monoclinic. With k = 1/2,1/2,1/2, neighboring Ni planes along the cube diagonal have opposite moments.

# %%
parent = structure.parent_space_group
print('Parent group:', parent['name_h_m_alt'], parent['it_number'])
print('Parent to magnetic cell:', parent['child_transform_pp_abc'])
print('Propagation vector:', structure.parent_propagation_vector['k1'].kxkykz)
print('Magnetic cell a:', structure.cell.length_a.value, 'Å')

# %% [markdown]
# <a id="step-03"></a>3. Locate the time-reversing translation. A magnetic centring vector is a translation that moves the magnetic structure onto itself. A centring vector ending in -1 combines a translation with time reversal, so it reverses the moment of the atom it moves. 16 of the 32 centring vectors do this, for example x+3/4,y+3/4,z,-1. These anti-translations make the group Type IV.

# %%
# A time-reversing translation is a centring vector ending in -1.
centerings = structure.space_group_symop_magn_centering
anti_translations = [xyz for _, xyz in centerings if xyz.endswith(',-1')]
print(len(centerings), 'centring vectors,', len(anti_translations), 'with time reversal')
print('For example:', anti_translations[0])

# %% [markdown]
# <a id="step-04"></a>4. Inspect the Wyckoff position of Ni. A Wyckoff position is a set of points with the same site symmetry, named by a letter. Ni sits at (0, 0, 0) on Wyckoff position c. The site fixes all three coordinates, so none of them is fitted.

# %%
site = structure.atom_sites['Ni']
position = site.fract_x.value, site.fract_y.value, site.fract_z.value
print(site.id, 'on Wyckoff position', site.wyckoff_letter, 'at', position)

# %% [markdown]
# <a id="step-05"></a>5. Inspect its tied moment components. The symmetry form, My,My,Mz in the file and Mx,Mx,Mz in the App, means Mx always equals My, and the constraint moment_z = -2 * moment_y holds the direction, so only My is fitted. The moment starts at (0.5, 0.5, −1.0) μB.

# %%
moment = structure.atom_site_moment['Ni']
print(moment.symmform)
for value in (moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z):
    print(value, 'tied by symmetry' if value.symmetry_constrained else 'free to fit')

# %% [markdown]
# <a id="step-06"></a>6. Run the prepared fit. The fit converges after 5 iterations at reduced χ² 1.05 and Rwp 5.04 %. Compare the fitted scale 0.0998(3) and W 0.4093(7) degrees squared with the simulation’s 0.1000 and 0.4100. The fitted moment is (0.777(6), 0.777(6), −1.554(12)) μB, compared with (0.78, 0.78, −1.56) μB in the simulation. Mx and Mz follow My. Parentheses give the standard uncertainty in the last digits.

# %%
project.analysis.fit()
print('Scale:', experiment.linked_structures['nio'].scale)
print('W:', experiment.instrument_profile.broad_gauss_w, 'degrees squared')
print('Moment (μB):', moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z)

project.display.fit.results()

# %% [markdown]
# <a id="step-07"></a>7. Save the result. The saved file holds My rounded to its s.u., 0.7770(56), and Mx, which follows it, as 0.7770.

# %%
project.save_as('nio_type_iv')

# %% [markdown]
# <a id="step-08"></a>8. Reopen the result. On the command line, a calculation that writes nothing reads every file of the saved project; it takes about 8 s here.

# %%
reopened = edi.Project.load('nio_type_iv')
saved = reopened.structures['nio']

# %% [markdown]
# <a id="step-09"></a>9. Verify that the group, the cell setting and the tied moment survive. The reopened project keeps C_c 2/c, BNS 15.90, the transform 2a,2b,2c;0,0,0, the 32 centring vectors and the 8.35 Å cell. Its Ni moment still reads My,My,Mz, with Mx equal to My: 0.777 μB.

# %%
print('space_group_magn',
      'kept' if saved.space_group_magn == structure.space_group_magn else 'changed')
print('parent_space_group',
      'kept' if saved.parent_space_group == structure.parent_space_group else 'changed')
print('space_group_symop_magn_centering',
      'kept' if saved.space_group_symop_magn_centering == structure.space_group_symop_magn_centering else 'changed')
print('length_a', structure.cell.length_a, saved.cell.length_a)
print('length_b', structure.cell.length_b, saved.cell.length_b)
print('length_c', structure.cell.length_c, saved.cell.length_c)
moment = saved.atom_site_moment['Ni']
print(moment.symmform, moment.crystalaxis_x, moment.crystalaxis_y, moment.crystalaxis_z)
print('Mx equals My:', moment.crystalaxis_x.value == moment.crystalaxis_y.value)

# %% [markdown]
# ## Result
#
# - The fit ends with reduced χ² 1.05 and Rwp 5.04 % after 5 iterations, with 3 free parameters: scale 0.0998(3), W 0.4093(7), Ni moment (0.777(6), 0.777(6), −1.554(12)) μB, about 1.9 μB in size.
# - The pattern was calculated with scale 0.1, W 0.41 and the moment (0.78, 0.78, −1.56) μB, 1.91 μB in size: every fitted value is within one standard uncertainty of it.
# - After the reopen, the magnetic group C_c 2/c (BNS 15.90), the parent group Fm-3m, the transform 2a,2b,2c;0,0,0, the 32 centring vectors, the 8.35 Å cell and the tie Mx = My are unchanged.
# - Whole numbers, such as numbers of parameters, points and rows, match exactly. Fitted values and fit statistics match within 1 in the last digit shown.

# %% [markdown]
# ## Next
#
# [5.6. Fit a magnetic single crystal](https://easydiffraction.org/python/tutorials/lessons/5.6/)
