"""2.1. Build a structure by hand."""
# %% [markdown]
# # 2.1. Build a structure by hand
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/2.1/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/2.1/)
#
# **Before this** [1.1. Open, save and find your way](https://easydiffraction.org/python/tutorials/lessons/1.1/), [1.2. Your first calculated pattern](https://easydiffraction.org/python/tutorials/lessons/1.2/)
#
# ## What you will learn
#
# - Enter a space group, a unit cell and atom sites.
# - Link a structure to a calculation experiment.

# %% [markdown]
# ## Starting state
#
# Start from a new empty project. The lesson builds lbco by hand from the values it gives, then loads the HRPT calculation experiment from the collection. Downloads from the collection: pd-neut-cwl_lbco_simulation-hrpt, 0.8 kB.
#

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Create a new empty project. The project is named lbco: it is the folder and its project.edi. The structure you add next is a block inside the project, and it is named lbco too.

# %%
project = edi.Project(name='lbco')

# %% [markdown]
# <a id="step-02"></a>2. Add a crystal structure named lbco. The HRPT experiment loaded later links its structure by this name.

# %%
project.structures.create(name='lbco')
structure = project.structures['lbco']

# %% [markdown]
# <a id="step-03"></a>3. Set the space group P m -3 m.

# %%
structure.space_group.name_h_m = 'P m -3 m'

# %% [markdown]
# <a id="step-04"></a>4. Set the cell length a to 3.88 Å. The cell is cubic, so the lengths b and c equal a, and all angles are 90°: a is the only value to set.

# %%
# edi sets b and c from a by symmetry when it calculates, in step 11.
structure.cell.length_a = 3.88

# %% [markdown]
# <a id="step-05"></a>5. Add La on site a with occupancy 0.5. La sits at the fractional coordinates 0, 0, 0, with the isotropic displacement B iso 0.5 Å².

# %%
structure.atom_sites.create(
    id='La',
    type_symbol='La',
    fract_x=0,
    fract_y=0,
    fract_z=0,
    wyckoff_letter='a',
    occupancy=0.5,
    adp_iso=0.5,
)

# %% [markdown]
# <a id="step-06"></a>6. Add Ba on site a with occupancy 0.5. Ba shares the site with La: the same coordinates 0, 0, 0, and B iso 0.5 Å².

# %%
structure.atom_sites.create(
    id='Ba',
    type_symbol='Ba',
    fract_x=0,
    fract_y=0,
    fract_z=0,
    wyckoff_letter='a',
    occupancy=0.5,
    adp_iso=0.5,
)

# %% [markdown]
# <a id="step-07"></a>7. Add Co on site b. Co sits at 0.5, 0.5, 0.5, with occupancy 1 and B iso 0.5 Å².

# %%
structure.atom_sites.create(
    id='Co',
    type_symbol='Co',
    fract_x=0.5,
    fract_y=0.5,
    fract_z=0.5,
    wyckoff_letter='b',
    occupancy=1,
    adp_iso=0.5,
)

# %% [markdown]
# <a id="step-08"></a>8. Add O on site c. O sits at 0, 0.5, 0.5, with occupancy 1 and B iso 0.5 Å². The structure view then shows the cell with its four sites.

# %%
structure.atom_sites.create(
    id='O',
    type_symbol='O',
    fract_x=0,
    fract_y=0.5,
    fract_z=0.5,
    wyckoff_letter='c',
    occupancy=1,
    adp_iso=0.5,
)
# The view needs a notebook with an internet connection, as in lesson 1.1, step 2.
project.display.structure('lbco')

# %% [markdown]
# <a id="step-09"></a>9. Load the HRPT experiment pd-neut-cwl_lbco_simulation-hrpt from the web.

# %%
path = edi.download_data('pd-neut-cwl_lbco_simulation-hrpt', destination='data')
project.experiments.add_from_edi_path(path)
experiment = project.experiments['hrpt']

# %% [markdown]
# <a id="step-10"></a>10. Check that hrpt links lbco at scale 10.

# %%
print(experiment.linked_structures['lbco'].scale)

# %% [markdown]
# <a id="step-11"></a>11. Calculate the pattern. The tallest point is at 2θ = 38.95°, intensity 4134.25, under the reflection (1 1 1): the same as the supplied example of lesson 1.2.

# %%
import numpy as np

project.calculate()
project.display.pattern('hrpt')
# The calculation applied the symmetry: b and c now equal a.
print(structure.cell.length_a, structure.cell.length_b, structure.cell.length_c)
data = experiment.data
tallest = np.argmax(data.intensity_calc)
print(len(data.two_theta), 'points')
print(f'tallest point: 2θ = {data.two_theta[tallest]:.2f}°, intensity = {data.intensity_calc[tallest]:.2f}')

# %% [markdown]
# ## Result
#
# - The hand-built lbco with the HRPT experiment gives a 3001-point pattern. Its tallest point is at 2θ = 38.95°, intensity 4134.25, the same as the supplied example of lesson 1.2. Lesson 2.2 compares the two patterns point by point.
# - Accept 2θ within ±0.01° and intensities within ±0.01 of the values above; the point count matches exactly.

# %% [markdown]
# ## Next
#
# [2.2. Load from CIF and check it against the hand-built model](https://easydiffraction.org/python/tutorials/lessons/2.2/)
