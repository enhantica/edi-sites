"""7.3. Use your own assistant."""
# %% [markdown]
# # 7.3. Use your own assistant
#
# Level Intermediate.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/7.3/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/7.3/)
#
# **Before this** [1.1. Open, save and find your way](https://easydiffraction.org/python/tutorials/lessons/1.1/), [3.4. Fit quality and the report](https://easydiffraction.org/python/tutorials/lessons/3.4/)
#
# ## What you will learn
#
# - Give an outside assistant the published instructions and case data.
# - Verify the resulting project independently.

# %% [markdown]
# ## Starting state
#
# Supply a clean directory with the LBCO structure and HRPT data. Use a fresh project output path.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Give the assistant the published interface instructions. Share the [index for assistants](https://easydiffraction.org/llms.txt) and the guide for the interface you want: [Python](https://easydiffraction.org/python/tutorials/assistant/) or [command line](https://easydiffraction.org/cli/tutorials/assistant/). Use the file names in the next two steps.

# %%
# Give your assistant https://easydiffraction.org/llms.txt and the Fit with your own
# AI assistant page. On your machine it can also read the package's built-in help:
help(edi.download_data)

# %% [markdown]
# <a id="step-02"></a>2. Provide the structure file. Share [tutorial-lbco.cif](https://raw.githubusercontent.com/enhantica/edi-data/main/structures/tutorial-lbco.cif) from [enhantica/edi-data](https://github.com/enhantica/edi-data).

# %%
# The structure file tutorial-lbco.cif from the data collection
cif = edi.download_data('tutorial-lbco', destination='inputs')
print(open(cif, encoding='utf-8').read())

# %% [markdown]
# <a id="step-03"></a>3. Provide the data file. Share [pd-neut-cwl_lbco-hrpt-hrpt.xye](https://raw.githubusercontent.com/enhantica/edi-data/main/data/pd-neut-cwl_lbco-hrpt-hrpt.xye) from [enhantica/edi-data](https://github.com/enhantica/edi-data).

# %%
# The HRPT data file from the same collection: 2θ, intensity, its s.u.
data = edi.download_data('pd-neut-cwl_lbco-hrpt-hrpt-data', destination='inputs')
lines = open(data, encoding='utf-8').read().splitlines()
print(len(lines), 'lines; the first two:', lines[:2])

# %% [markdown]
# <a id="step-04"></a>4. Ask for a notebook or saved project. Use a clean directory with the two inputs in `inputs`. Ask the assistant to save your project to `lbco_ai`. The worked answer saves to `lbco_worked` so you can run it first without changing your project. Step 7 compares either folder with a separate reference fit.

# %%
# What you ask your assistant, with the instructions and the two files attached
prompt = '''Use the edi instructions I gave you. Fit the HRPT data in inputs/pd-neut-cwl_lbco-hrpt-hrpt.xye
(PSI, constant-wavelength neutrons, 1.494 Å) with the structure in inputs/tutorial-lbco.cif.
Use a single fit with structure id lbco and experiment id hrpt. Keep the structure in the CIF
and keep every observation and its uncertainty from the XYE. Use the Thompson–Cox–Hastings
pseudo-Voigt profile (cwl_tch_pseudo_voigt), a cutoff of 30 FWHM and fixed X = 0. Set no
absorption correction. Exclude 0–5° and 165–180° in 2θ. Use a manual line-segment background
with fixed positions at 10°, 30°, 50°, 110° and 165° in 2θ.
Free only the cell length a, the scale, the 2θ zero, U, V, W and Y, the five background
intensities, and B iso of La, Co and O. Tie B iso of Ba to B iso of La with the aliases
biso_Ba and biso_La and the equation biso_Ba = biso_La.
Write a Python script that builds the project, fits it and saves it as lbco_ai.'''
print(prompt)
# Below is one answer an assistant may give: a worked example, written out here so the
# lesson runs the same without an assistant. It starts from the inputs folder of steps 2 and 3
# and saves to its own folder, lbco_worked, so it never replaces the lbco_ai folder your own
# assistant writes. To check your assistant's project, use lbco_ai in place of lbco_worked from step 6 on.
project = edi.Project(name='lbco_worked')
project.metadata.title = 'LBCO HRPT, built by an assistant'
project.structures.add_from_cif_path(cif)
structure = project.structures['lbco']
project.experiments.add_from_data_path(
    name='hrpt',
    data_path=data,
    sample_form='powder',
    beam_mode='constant wavelength',
    radiation_probe='neutron',
    scattering_type='bragg',
)
experiment = project.experiments['hrpt']
experiment.instrument.setup_wavelength = 1.494
experiment.instrument.calib_twotheta_offset = 0.3
experiment.peak_profile.function = 'cwl_tch_pseudo_voigt'
experiment.peak_profile.cutoff_widths = 30
experiment.excluded_regions.create(start=0, end=5)
experiment.excluded_regions.create(start=165, end=180)
experiment.instrument_profile.broad_gauss_u = 0.08
experiment.instrument_profile.broad_gauss_v = -0.1
experiment.instrument_profile.broad_gauss_w = 0.1
experiment.instrument_profile.broad_lorentz_y = 0.08
experiment.linked_structures.create(structure_id='lbco', scale=9)
for position in (10, 30, 50, 110, 165):
    experiment.background.create(position=position, intensity=160)
# The free parameters the prompt names
structure.cell.length_a.free = True
for site in ('La', 'Co', 'O'):
    structure.atom_sites[site].adp_iso.free = True
experiment.linked_structures['lbco'].scale.free = True
experiment.instrument.calib_twotheta_offset.free = True
experiment.instrument_profile.broad_gauss_u.free = True
experiment.instrument_profile.broad_gauss_v.free = True
experiment.instrument_profile.broad_gauss_w.free = True
experiment.instrument_profile.broad_lorentz_y.free = True
for point in experiment.background:
    point.intensity.free = True
# La and Ba share one site: tie B iso of Ba to that of La
project.analysis.aliases.create(id='biso_La', param=structure.atom_sites['La'].adp_iso)
project.analysis.aliases.create(id='biso_Ba', param=structure.atom_sites['Ba'].adp_iso)
project.analysis.constraints.create(id='biso_Ba', expression='biso_Ba = biso_La')

# %% [markdown]
# <a id="step-05"></a>5. Run the produced analysis.

# %%
from pathlib import Path

if Path('lbco_worked').exists():
    raise FileExistsError('lbco_worked exists. Run the worked answer in a fresh directory.')

result = project.analysis.fit()
project.save_as('lbco_worked')
print('Saved the worked fit to lbco_worked')
project.display.fit.results()

# %% [markdown]
# <a id="step-06"></a>6. Open the resulting project.

# %%
# Load the folder the worked answer saved, the one holding its project.edi;
# for your own assistant's project, load lbco_ai
reopened = edi.Project.load('lbco_worked')
print(reopened.location, reopened.metadata.title)
print(reopened.structures.names, reopened.experiments.names)

# %% [markdown]
# <a id="step-07"></a>7. Inspect its fitted result. Check that a forward calculation with the reopened values reproduces the saved pattern, reduced χ² and Rwp. Compare the current Free settings with the saved fit. The command-line check fits a temporary copy to read its current free parameter IDs. Your original project stays unchanged. These checks show that the result agrees with the saved model. A saved project cannot identify who ran the fit. Compare the project with the reference fit. Both must record `_fit_result.success true`. Reduced χ² must agree within 0.01, Rwp within 0.001 (0.1 %) and the cell length a within 0.0001 Å. The other fitted values must agree within about their s.u. in the reference fit: B iso within 0.02 Å², the 2θ offset within 0.001°, U, V, W and Y within 0.003, 0.007, 0.003 and 0.002, the scale within 0.05 and each background intensity within 1. Check that the fixed model, enabled structure links, Shared settings, measurements and uncertainty, the enabled constraint and its aliases all agree with the reference. Compare which observations enter the fit. An exclusion outside the measured range changes no observation. In the desktop app, copy the folder path from **Location** on the **Project** page. In the Web App, find the `lbco_ai` folder you selected with **Open project folder…** in your computer's file manager. The browser may show the folder name or **In this browser only** under **Location**. If the project exists only in the browser, retrieve the original output from your assistant and open its folder again. Confirm that `project.edi` is directly inside. To copy the full folder path, select the folder in Finder and press Option+Command+C on macOS. On Windows, open `lbco_ai` in File Explorer before copying the address bar. On Linux, run `pwd -P` in a terminal in the folder. Run the check on that computer from a fresh working directory. Replace the `folder` assignment with the path in quotes, such as `folder = r'C:\My Projects\lbco_ai'` in Python or `folder='/path/to/My Projects/lbco_ai'` in Bash. A positive verdict for `lbco_worked` checks the worked answer only.

# %%
from math import isclose, sqrt
from os import environ
from pathlib import Path

# The folder to check: the worked answer's; for your own assistant's project, lbco_ai
folder = environ.get('EDI_LESSON_PROJECT', 'lbco_worked')
reopened = edi.Project.load(folder)


def saved(folder):
    """The _fit_result values and the _fit_parameter ids that a project folder's analysis.edi holds."""
    stats, ids, in_ids = {}, [], False
    for line in Path(folder, 'analysis', 'analysis.edi').read_text(encoding='utf-8').splitlines():
        fields = line.split()
        if line.startswith('_fit_parameter.'):
            in_ids = True
        elif in_ids and fields:
            # The constrained Ba companion can have its own saved Undo Fit slot.
            if fields[0] != 'structure.Ba.adp_iso':
                # A project made in Python can keep Y with the instrument; the reference has it with lbco.
                ids.append(fields[0].replace('hrpt.broad_lorentz_y', 'hrpt.lbco.size_lorentz'))
        else:
            in_ids = False
        if len(fields) == 2 and fields[0].startswith('_fit_result.'):
            key = fields[0].removeprefix('_fit_result.')
            if key == 'success':
                stats[key] = fields[1]
            else:
                try:
                    stats[key] = float(fields[1])
                except ValueError:
                    pass
    return stats, sorted(ids)


# The reference fit: the catalogue project, fitted as it comes and saved to control
if Path('control').exists():
    raise FileExistsError('control exists. Verify in a fresh directory with the folder to check.')
control = edi.Project.load(edi.download_data('pd-neut-cwl_lbco-hrpt', destination='data'))
control.analysis.fit()
control.save_as('control')
# The fitted result each folder saved; opening a project does not fit it again
(mine, mine_free), (theirs, theirs_free) = saved(folder), saved('control')
for name, stats in ((folder, mine), ('control', theirs)):
    print(f'{name}: reduced χ² {stats.get("reduced_chi_square")}, free {stats.get("n_free_parameters", 0):.0f},',
          f'Rwp {stats.get("prof_wr_factor")}')
# Each check prints "same ..." or "different ..."; the cell ends with an error if any check differs
different = []


def check(what, same):
    print(('same ' if same else 'different ') + what)
    if not same:
        different.append(what)


def near(what, a, b, tolerance):
    check(f'{what}: {a} and {b}', a is not None and b is not None and abs(a - b) <= tolerance)


def check_saved_pattern(path, model, stats):
    """Compare the original fit curve and statistics with a forward calculation."""
    source = Path(path, 'experiments', 'hrpt.edi').read_text(encoding='utf-8')
    _, marker, rows = source.partition('_data.calc_status\n')
    if not marker:
        raise ValueError(f'{path} does not contain a saved fit pattern')
    saved = []
    for line in rows.splitlines():
        if not line or line.startswith(('_', 'loop_', '#')):
            break
        angle, _, _, measured, su, fitted, _, status = line.split()
        saved.append((float(angle), float(measured), float(su), float(fitted), status))
    model.analysis.calculate()
    data = model.experiments['hrpt'].data
    points = 0
    residual_sum, measured_sum = 0.0, 0.0
    current = zip(data.two_theta, data.intensity_calc, data.calc_status, strict=True)
    for (angle, measured, su, fitted, status), (current_angle, calculated, current_status) in zip(
        saved, current, strict=True
    ):
        if (angle != current_angle or status != current_status
                or not isclose(fitted, calculated, rel_tol=0.00001, abs_tol=0.00001)):
            raise ValueError(f'{path} has a stale saved fit pattern at {angle} degrees')
        if status == 'incl':
            points += 1
            residual_sum += ((measured - calculated) / su) ** 2
            measured_sum += (measured / su) ** 2
    degrees_of_freedom = points - len(model.free_parameters)
    check(f'{path} current fitted points', points == stats.get('n_data_points'))
    check(f'{path} current degrees of freedom', degrees_of_freedom == stats.get('degrees_of_freedom'))
    near(f'{path} reduced χ² from the current pattern', residual_sum / degrees_of_freedom,
         stats.get('reduced_chi_square'), 0.0001)
    near(f'{path} Rwp from the current pattern', sqrt(residual_sum / measured_sum),
         stats.get('prof_wr_factor'), 0.00001)


def parameter_settings(model):
    """The parameters that are free or shared, Y under the one name."""
    one_name = {'broad_lorentz_y': 'size_lorentz'}
    return sorted((one_name.get(p.name, p.name), p.free, p.shared)
                  for p in model.parameters if p.free or p.shared)


check('one LBCO structure and one HRPT experiment', reopened.structures.names == control.structures.names == ['lbco']
      and reopened.experiments.names == control.experiments.names == ['hrpt'])
check('current Free and Shared flags', parameter_settings(reopened) == parameter_settings(control))
for name, model, stats in ((folder, reopened, mine), ('control', control, theirs)):
    near(f'{name} current free parameter count', len(model.free_parameters),
         stats.get('n_free_parameters'), 0)
    check_saved_pattern(name, model, stats)


# Reduced χ² within 0.01, Rwp within 0.001 (0.1 %), the same numbers of fitted points and free parameters
check('saved fit success', mine.get('success') == theirs.get('success') == 'true')
near('reduced χ²', mine.get('reduced_chi_square'), theirs.get('reduced_chi_square'), 0.01)
near('Rwp', mine.get('prof_wr_factor'), theirs.get('prof_wr_factor'), 0.001)
near('fitted points', mine.get('n_data_points'), theirs.get('n_data_points'), 0)
near('free parameter count', mine.get('n_free_parameters'), theirs.get('n_free_parameters'), 0)
# The parameters each fit varied, by their full ids
check('free parameters', mine_free == theirs_free)
print('Expected free parameters:', *theirs_free, sep='\n  ')
if mine_free != theirs_free:
    print('Missing:', sorted(set(theirs_free) - set(mine_free)))
    print('Unexpected:', sorted(set(mine_free) - set(theirs_free)))
check('fitting mode', reopened.analysis.fitting_mode == control.analysis.fitting_mode == 'single')
check('minimizer settings', reopened.analysis.descent == control.analysis.descent
      and reopened.analysis.stop_rules == control.analysis.stop_rules)
# The same structure: cell length a within 0.0001 Å, the space group, the atom sites with
# occupancy and displacement type, and the fitted B iso of each site within 0.02 Å²
a, b = reopened.structures['lbco'], control.structures['lbco']
near('cell length a in Å', a.cell.length_a.value, b.cell.length_a.value, 0.0001)
check(f'space group: {a.space_group.name_h_m}', a.space_group.name_h_m == b.space_group.name_h_m)


def sites(structure):
    return [(s.id, s.type_symbol, s.fract_x.value, s.fract_y.value, s.fract_z.value, s.occupancy.value, str(s.adp_type))
            for s in structure.atom_sites]


check('atom sites', sites(a) == sites(b))
for site in b.atom_sites:
    near(f'B iso of {site.id} in Å²', a.atom_sites[site.id].adp_iso.value, site.adp_iso.value, 0.02)
# The same instrument and peak profile: the wavelength and peak type exactly, each fitted value
# within about its s.u. in the reference fit
e, f = reopened.experiments['hrpt'], control.experiments['hrpt']
for kind in (e.experiment_type, f.experiment_type):
    check('powder diffraction with constant-wavelength unpolarised neutrons', (
        kind.sample_form, kind.beam_mode, kind.radiation_probe, kind.scattering_type,
        kind.dimensionality, kind.polarisation,
    ) == (
        edi.SampleFormEnum.POWDER, edi.BeamModeEnum.CONSTANT_WAVELENGTH,
        edi.RadiationProbeEnum.NEUTRON, edi.ScatteringTypeEnum.BRAGG, '1d', 'unpolarised',
    ))
near('wavelength in Å', e.instrument.setup_wavelength.value, f.instrument.setup_wavelength.value, 0)
near('2θ offset in degrees', e.instrument.calib_twotheta_offset.value, f.instrument.calib_twotheta_offset.value, 0.001)
check(f'peak type: {e.peak_profile.function}', str(e.peak_profile.function) == str(f.peak_profile.function))
near('peak cutoff in FWHM', e.peak_profile.cutoff_widths, f.peak_profile.cutoff_widths, 0)
check('absorption model', e.absorption.type == f.absorption.type)
check('background model', e.background.type == f.background.type and
      e.background_estimate.mode == f.background_estimate.mode)
for name, actual, expected, tolerance in (
    ('U', e.instrument_profile.broad_gauss_u, f.instrument_profile.broad_gauss_u, 0.003),
    ('V', e.instrument_profile.broad_gauss_v, f.instrument_profile.broad_gauss_v, 0.007),
    ('W', e.instrument_profile.broad_gauss_w, f.instrument_profile.broad_gauss_w, 0.003),
):
    near(f'peak {name}', actual.value, expected.value, tolerance)
# TCH X and Y are the Lorentzian strain and size
def strain(experiment):
    """The profile's Lorentzian strain with the structure's own, where the project holds it apart."""
    own = [row.strain_lorentz.value or 0 for row in experiment.microstructure.values()]
    return experiment.instrument_profile.broad_lorentz_x.value + sum(own)

def size(experiment):
    """The profile's Lorentzian size with the structure's own, where the project holds it apart."""
    own = [row.size_lorentz.value or 0 for row in experiment.microstructure.values()]
    return experiment.instrument_profile.broad_lorentz_y.value + sum(own)

near('Lorentzian strain', strain(e), strain(f), 0)
near('Lorentzian size', size(e), size(f), 0.002)
check('linked structures and whether they are enabled',
      [(link.structure_id, link.enabled) for link in e.linked_structures]
      == [(link.structure_id, link.enabled) for link in f.linked_structures])
check('dataset weight', e.dataset_weight == f.dataset_weight)
near('scale', e.linked_structures['lbco'].scale.value, f.linked_structures['lbco'].scale.value, 0.05)
check('background positions', [p.position for p in e.background] == [p.position for p in f.background])
for mine_point, point in zip(e.background, f.background):
    near(f'background at {point.position}°', mine_point.intensity.value, point.intensity.value, 1)
# The same measured data: every 2θ, intensity and its s.u., which weights the fit
data, control_data = e.data, f.data
print(len(data.two_theta), 'points')
check('measured data', list(data.two_theta) == list(control_data.two_theta)
      and list(data.intensity_meas) == list(control_data.intensity_meas)
      and list(data.intensity_meas_su) == list(control_data.intensity_meas_su))
check('which measured points are included', list(data.calc_status) == list(control_data.calc_status))
# And the same constraint, with its aliases naming the same parameters
expressions = [sorted((c.id, c.enabled, c.expression) for c in project.analysis.constraints.values())
               for project in (reopened, control)]
print(expressions[0])
check('constraints', expressions[0] == expressions[1])
aliases = [sorted((x.id, x.parameter_unique_name) for x in project.analysis.aliases.values())
           for project in (reopened, control)]
print(aliases[0])
check('aliases', aliases[0] == aliases[1])
if different:
    raise ValueError(f'The project differs from the reference fit: {different}')


# %% [markdown]
# ## Result
#
# - The produced project and the reference fit give the same fit: reduced χ² about 1.30, 15 free parameters and Rwp about 7.2 %.
# - Both saved summaries must record `_fit_result.success true`, 15 free parameters, reduced χ² within 0.01 of the control and Rwp within 0.001 of the control. Step 7 checks that the reopened values reproduce the saved pattern and statistics, and that the current Free settings agree with the saved fit.
# - Both have the same free parameters, the same structure and atom sites, B iso, instrument, peak profile, scale and background within the tolerances of step 7, the same 3098 measured points and the same constraint, `biso_Ba = biso_La`, with the same aliases. Reduced χ² agrees within 0.01, Rwp within 0.001 and the cell length a within 0.0001 Å.
# - This lesson runs a worked answer. Check your own assistant's project, saved to lbco_ai, against the reference fit the same way.
