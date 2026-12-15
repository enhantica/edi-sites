"""6.1. Two phases in one pattern."""
# %% [markdown]
# # 6.1. Two phases in one pattern
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/6.1/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/6.1/)
#
# **Before this** [2.1. Build a structure by hand](https://easydiffraction.org/python/tutorials/lessons/2.1/), [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
#
# ## What you will learn
#
# - Read how two structures are linked to one experiment, and where a link is added.
# - Fit both phases with one shared peak profile and read their phase fractions.
# - Check how turning off a cylinder absorption correction changes the scales and phase fractions.

# %% [markdown]
# ## Starting state
#
# Use the SPODI YAlO₃ and Al₂O₃ case. Both structures come linked to the experiment already.
#
# - Case `pd-neut-cwl_yalo3-al2o3-spodi`: `analysis/analysis.edi`, `experiments/spodi.edi`, `project.edi`, `structures/Al2O3.edi`, `structures/YAlO3.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the supplied two-phase start.

# %%
path = edi.download_data('pd-neut-cwl_yalo3-al2o3-spodi', destination='data')
project = edi.Project.load(path)
experiment = project.experiments['spodi']

# %% [markdown]
# <a id="step-02"></a>2. Identify the two structures.

# %%
# Each structure has a name and a space group
for structure in project.structures:
    print(structure.name, structure.space_group.name_h_m)

# %% [markdown]
# <a id="step-03"></a>3. Find the link of the second structure. The example comes with both structures linked already, so this step reads the link rows. The comment shows the call that adds a link in your own project; this lesson does not run it.

# %%
# Al2O3 is linked already, in the second row
for link in experiment.linked_structures:
    print(link.structure_id)
# In your own project, add the link with a starting scale:
# experiment.linked_structures.create(structure_id='Al2O3', scale=0.2)

# %% [markdown]
# <a id="step-04"></a>4. Inspect the two linked scales.

# %%
# Each phase has its own scale; both are free in this example
for link in experiment.linked_structures:
    print(link.structure_id, 'scale', link.scale.value, 'free' if link.scale.free else 'fixed')

# %% [markdown]
# <a id="step-05"></a>5. Inspect the common peak profile.

# %%
# One peak profile for the whole experiment, shared by both phases
print(experiment.peak_profile.function)
print('broad_gauss_u', experiment.instrument_profile.broad_gauss_u.value)
print('broad_gauss_v', experiment.instrument_profile.broad_gauss_v.value)
print('broad_gauss_w', experiment.instrument_profile.broad_gauss_w.value)
print('mixing_eta_0', experiment.peak_profile.mixing_eta_0.value)

# %% [markdown]
# <a id="step-06"></a>6. Read the cylinder absorption correction. Absorption reduces the intensity that reaches the detector. The Hewat model estimates the loss in a cylindrical sample. μR is the absorption coefficient μ times the sample radius R, so it has no unit. Here μR is fixed at 0.0221.

# %%
absorption = experiment.absorption
print(absorption.type, 'μR', absorption.mu_r.value, 'free:', absorption.mu_r.free)

# %% [markdown]
# <a id="step-07"></a>7. Run the prepared fit.

# %%
with_absorption = project.analysis.fit()
if not with_absorption.success:
    raise ValueError(with_absorption.status)
project.display.fit.results()

# %% [markdown]
# <a id="step-08"></a>8. Inspect the phase fractions. A scale multiplies a phase's calculated pattern. The weight fraction is the share of the sample's mass, worked out from the scales and the cells.

# %%
# Scale, then weight fraction: about 0.992 for YAlO3 and 0.0078 (0.78 %) for Al2O3
print('structure, scale, weight fraction')
for link in experiment.linked_structures:
    print(link.structure_id, round(link.scale.value, 3), round(link.weight_fraction.value, 4))

# %% [markdown]
# <a id="step-09"></a>9. Inspect each phase's curve. At 25.70°, under the first **Al2O3** tick, the **Al2O3** curve is about 247 to 248 counts and the **YAlO3** curve about 7, from the tail of a nearby **YAlO3** peak: the reflection is **Al2O3**'s, but the other phase's curve is not zero there. The fit converges, but it leaves the B iso of Al in **Al2O3** at −0.39(25) Å², below 0 and about 1.6 s.u. from 0. A negative B iso has no physical meaning. Here **Al2O3** is 0.78 % of the sample and has few, weak peaks, so this pattern does not settle its displacements. Read its curve, not its B iso.

# %%
# Bragg ticks: reflections of each phase
phases = experiment.refln.structure_id
for name in ('YAlO3', 'Al2O3'):
    print(name, phases.count(name), 'reflections')
# The first Al2O3 reflection, at about 25.7°
first = phases.index('Al2O3')
print('First Al2O3 reflection at 2θ', round(experiment.refln.two_theta[first], 2))
# Near 25.7°: 2θ in degrees, then intensities: measured, total calculated, background,
# then each phase's own curve, in the structure order printed first
data = experiment.data
print('own curves in the order', data.component_presentation_order)
print('2θ (°), measured, total calculated, background, [own curves] (all intensities in counts)')
for i, x in enumerate(data.two_theta):
    if 25.55 <= x <= 25.85:
        own = [round(float(v), 1) for v in data.component_intensities_net[i]]
        print(x, data.intensity_meas[i], round(data.intensity_calc[i], 1), round(data.intensity_bkg[i], 1), own)
# The fit leaves B iso of Al in Al2O3 below 0
print(project.structures['Al2O3'].atom_sites['Al1'].adp_iso)
# The chart shades each phase's curve. It is HTML: it shows in JupyterLab or VS Code
project.display.pattern('spodi')

# %% [markdown]
# <a id="step-10"></a>10. Turn off the absorption correction. Keep the fitted structure and the same pattern. Removing the correction lets you see how the two free scales respond.

# %%
corrected_phases = {
    link.structure_id: (link.scale.value, link.weight_fraction.value)
    for link in experiment.linked_structures
}
experiment.absorption.type = 'none'
print(experiment.absorption.type)

# %% [markdown]
# <a id="step-11"></a>11. Refit with the correction off. Refit the same pattern with the same free parameters. Compare the reduced χ² with the value from the first fit.

# %%
without_absorption = project.analysis.fit()
if not without_absorption.success:
    raise ValueError(without_absorption.status)
print(f'Hewat: reduced χ² {with_absorption.reduced_chi_square:.4f}')
print(f'No correction: reduced χ² {without_absorption.reduced_chi_square:.4f}')

# %% [markdown]
# <a id="step-12"></a>12. Compare the fitted scales and weight fractions. With μR at 0.0221, the Hewat model transmits about 96.3 % of the intensity across this pattern. With the correction off, the fit absorbs that nearly uniform change into both scales. Their ratio hardly changes, so the Al₂O₃ fraction remains about 0.78 %.

# %%
print('Phase       Hewat scale   No correction   Hewat weight %   No correction %')
for link in experiment.linked_structures:
    before_scale, before_fraction = corrected_phases[link.structure_id]
    print(f'{link.structure_id:<10s} {before_scale:11.3f} {link.scale.value:15.3f} '
          f'{100 * before_fraction:16.2f} {100 * link.weight_fraction.value:17.2f}')

# %% [markdown]
# ## Result
#
# - Check the saved structure link rows: the structure, its scale, then its weight fraction.
# - `YAlO3 27.919(77) 0.9922244185235997(0.00049528990293157835)` from saved `yap/experiments/spodi.edi`: scale about 27.92, weight fraction about 0.992.
# - `Al2O3 0.187(12) 0.007775581476400308(0.00049528990293157835)` from saved `yap/experiments/spodi.edi`: scale about 0.187, weight fraction about 0.0078, or 0.78 %.
# - Python prints the weight fractions straight after the fit, from the unrounded scales: 0.9922 and 0.0078, the same to 4 decimals.
# - Without the correction, reduced χ² stays near 9.73 (within 0.01). Both scales fall by about 3.7 % (about 27.92 to 26.88 and 0.187 to 0.180). The phase fractions agree to four decimal places. On the command line, `yap` holds the Hewat fit and `yap-no-absorption` holds the fit without the correction.

# %% [markdown]
# ## Next
#
# [6.2. Joint fit of neutron and X-ray data](https://easydiffraction.org/python/tutorials/lessons/6.2/)
