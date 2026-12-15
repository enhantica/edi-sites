"""3.17. A sample with an instrument file."""
# %% [markdown]
# # 3.17. A sample with an instrument file
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.17/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.17/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Start from the instrument file of the diffractometer, as a user is given it, without fitting the standard.
# - Load it into a new experiment before its data and fit only the sample's terms and its crystallite size.

# %% [markdown]
# ## Starting state
#
# Start from a new empty project. The nanocrystalline CeO₂ of the size-strain round robin measured in Le Mans with the Cu Kα doublet, whose small crystallites broaden its lines. The instrument file `lemans.irf` is the one lesson 3.15 exports from the standard, published with the sample case as `pd-xray-cwl_ceo2-round-robin_sample-lemans`. Downloads from the collection: pd-xray-cwl_ceo2-round-robin_sample-lemans, pd-xray-cwl_ceo2-round-robin_sample-broadened and pd-xray-cwl_ceo2-round-robin_sample-sample-data.
#

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Part 2, for users: start a sample from the provided instrument file. An experiment takes its instrument file before its first observations, so the file sets up the experiment the data then fill.

# %%
import shutil

# The provided instrument file, saved under the name Part 1 of lesson 3.15 exports.
irf = shutil.copy(edi.download_data('pd-xray-cwl_ceo2-round-robin_sample-lemans', destination='data'), 'lemans.irf')
project = edi.Project(name='ceo2_sample')
path = edi.download_data('pd-xray-cwl_ceo2-round-robin_sample-broadened', destination='data')
project.structures.add_from_edi_path(path)
sample = edi.ExperimentFactory.from_scratch(
    name='sample', sample_form='powder', beam_mode='constant wavelength', radiation_probe='xray',
)
sample.load_instrument_file(irf)
path = edi.download_data('pd-xray-cwl_ceo2-round-robin_sample-sample-data', destination='data')
sample.data = edi.ExperimentFactory.from_data_path(
    name='observations', data_path=path, beam_mode='constant wavelength', radiation_probe='xray',
).data
sample.linked_structures.create(structure_id='broadened', scale=1)
sample.peak_profile.cutoff_widths = 30
sample.background.type = 'chebyshev'
sample.background_x_min = 20
sample.background_x_max = 150
terms = []
for order in range(6):
    term = edi.PolynomialTerm()
    term.order = order
    term.coef = 100.0 if order == 0 else 0.0
    terms.append(term)
sample.background_terms = terms
project.experiments.add(sample)
print(sample.instrument_file)


# %% [markdown]
# <a id="step-02"></a>2. Free only the sample's terms. Everything the instrument file set stays fixed. 11 sample parameters are free. The atomic displacements stay fixed, as on these data without an absorption correction they would go negative.

# %%
for parameter in project.free_parameters:
    parameter.free = False
sample.microstructure.create(structure_id='broadened',  size_model='isotropic', size_lorentz=0.1, size_gauss=0.03)
size = sample.microstructure['broadened']
for parameter in [
    size.size_lorentz,
    size.size_gauss,
sample.linked_structures['broadened'].scale,
    sample.instrument.calib_twotheta_offset,
    project.structures['broadened'].cell.length_a,
    *[term.coef for term in sample.background_terms],
]:
    parameter.free = True
project.display.parameters.free()

# %% [markdown]
# <a id="step-03"></a>3. Fit the sample. The fit changes only the sample's terms. In the Python and CLI walkthroughs, Size L ends near 0.150° and Size G near 0.0416°².

# %%
project.analysis.fit()
project.display.fit.results()
project.display.pattern('sample')

# %% [markdown]
# <a id="step-04"></a>4. Turn the size terms into a crystallite size. The two widths give the size profile's integral breadth, and the volume-weighted size follows as λ/β, the round robin's equation 18 at cos θ = 1: about 228 Å. The round robin found 224 (1) Å on this instrument with the standard's strain, and between 216 Å and 227 Å on the other laboratory instruments.

# %%
import math

wavelength = sample.instrument.setup_wavelength.value
lorentz = math.pi / 2 * size.size_lorentz.value
gauss = math.sqrt(size.size_gauss.value) / 2 * math.sqrt(math.pi / math.log(2))
k = lorentz / (math.sqrt(math.pi) * gauss)
breadth = gauss * math.exp(-k * k) / math.erfc(k)
print(f'volume-weighted size: {wavelength / math.radians(breadth):.0f} Å')

# %% [markdown]
# ## Result
#
# - In the App: **Success**, 11 free sample parameters, reduced χ² 8.48.
# - In Python and the CLI: **Success**, 11 free sample parameters, reduced χ² 8.48, Size L 0.150° and Size G 0.0416°², volume-weighted size 228 Å.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters and points match exactly.

# %% [markdown]
# ## Next
#
# [4.1. Load reflections and set the experiment](https://easydiffraction.org/python/tutorials/lessons/4.1/)
