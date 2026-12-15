"""3.11. Le Bail and Pawley fitting."""
# %% [markdown]
# # 3.11. Le Bail and Pawley fitting
#
# Level Advanced.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.11/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.11/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/), [3.6. Peak profile and asymmetry](https://easydiffraction.org/python/tutorials/lessons/3.6/)
#
# ## What you will learn
#
# - Switch a structure from Rietveld to Le Bail or Pawley.
# - Read the extracted intensities, with an s.u. (Pawley) or without one (Le Bail).

# %% [markdown]
# ## Starting state
#
# Two examples from the collection, each a ready Rietveld fit: the LBCO neutron example, which you switch to Le Bail, and the laboratory PbSO₄ X-ray example, which you switch to Pawley.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`
# - Case `pd-xray-cwl_pbso4-lab`: `analysis/analysis.edi`, `experiments/lab.edi`, `project.edi`, `structures/pbso4.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the LBCO example and switch it to Le Bail. Use a source build for Python and the command line. In a checkout of the [EasyDiffraction source](https://github.com/enhantica/edi) that includes Le Bail and Pawley extraction, run `pixi run core-build`. Start JupyterLab with `pixi run jupyter lab` from that checkout and use its Python kernel. For the CLI, enter `pixi shell` there and run the commands in a new working directory. The example is a Rietveld fit: its peak intensities come from the atoms. With the calculation method `le_bail`, the fit takes each peak intensity from the measured pattern instead.

# %%
if not hasattr(edi.Structure, "calc_method"):
    raise RuntimeError('Use an EasyDiffraction build with Le Bail and Pawley extraction. See the setup instructions above.')

path = edi.download_data('pd-neut-cwl_lbco-hrpt', destination='data')
project = edi.Project.load(path)
structure = project.structures['lbco']
experiment = project.experiments['hrpt']
structure.calc_method = 'le_bail'

# %% [markdown]
# <a id="step-02"></a>2. Check the structure calculation method.

# %%
print(structure.calc_method)

# %% [markdown]
# <a id="step-03"></a>3. Run the Le Bail fit. The fit ends at reduced χ² 1.41 with 30 extracted intensities, one per reflection. Its 11 free parameters are the cell, profile, zero and background: Le Bail intensities are not fit parameters.

# %%
project.analysis.fit()
# The results table needs a notebook front end that shows HTML output, such as JupyterLab or VS Code,
# and a network connection, because it loads its library from the web.
project.display.fit.results()

# %% [markdown]
# <a id="step-04"></a>4. Inspect the extracted intensity table. After each fit step, Le Bail shares the measured counts out between the reflections, so its intensities have no s.u. Find 1 1 1 with F² 4.380 and 2 0 0 with F² 6.366 in every version. Python lists the rows by hkl, the command line by 2θ. The fit extracts 30 intensities, but the reflections table, **Reflections** in the app, has 28 rows, the last at 157.08°. The other two, 3 3 3 and 5 1 1, lie at about 172°, past the last measured point at 164.85°.

# %%
rows = experiment.extracted_intensities
print(len(rows), 'extracted intensities')
print('h k l F2')
for row in rows[:10]:
    print(row.index_h, row.index_k, row.index_l, f'{row.f_squared:.3f}')
# The reflections table lists only the reflections the calculated pattern reaches
refln = experiment.refln
print(len(refln.two_theta), 'rows in the reflections table, the last at 2θ', round(max(refln.two_theta), 2))

# %% [markdown]
# <a id="step-05"></a>5. Open the PbSO₄ example and switch it to Pawley. Pawley fits each intensity as a parameter of the fit, so each one that stays free gets an s.u. This example is a different sample measured with X-rays, so compare what each method gives, not the two fit scores.

# %%
path = edi.download_data('pd-xray-cwl_pbso4-lab', destination='data')
pawley = edi.Project.load(path)
pbso4 = pawley.structures['pbso4']
lab = pawley.experiments['lab']
pbso4.calc_method = 'pawley'

# %% [markdown]
# <a id="step-06"></a>6. Check its structure calculation method.

# %%
print(pbso4.calc_method)

# %% [markdown]
# <a id="step-07"></a>7. Run the Pawley fit. The fit ends at reduced χ² 2.20 with 397 extracted intensities. In Python and on the command line, the first line of the fit counts 16 free parameters: the cell, zero, profile, asymmetry and background. The intensities come on top. 52 of them end at zero, the lowest value Pawley allows, and stay there without an s.u. The other 345 are free, so the saved result counts 361 free parameters.

# %%
fit = pawley.analysis.fit()
pawley.display.fit.results()
rows = lab.extracted_intensities
print(len(rows), 'extracted intensities')
held = [row for row in rows if row.f_squared_su is None]
print(len(held), 'held at zero')
free_count = len(fit.values) + len(rows) - len(held)
print(free_count, 'free parameters including intensities')
if len(held) != 52 or any(row.f_squared != 0 for row in held) or free_count != 361:
    raise ValueError('The Pawley intensity count or lower-bound result differs from the reference.')

# %% [markdown]
# <a id="step-08"></a>8. Read the Pawley intensities and their s.u. Unlike Le Bail, each free Pawley intensity has an s.u.: 1 0 1 has F² 464.54 with an s.u. of 18.36. The 52 intensities held at zero are not free, so they have no s.u. Python and the command line write all 397 rows to `pbso4_pawley_intensities.txt`, in hkl order, with the s.u. left empty for those 52. The command line reads the saved project, which keeps the s.u. to two digits, rounded up: there 1 0 1 reads 465 with an s.u. of 19. The app shows the table but has no export of it. The reflections table, **Reflections** in the app, has 389 rows, the last at 163.10°. The other 8 intensities belong to reflections above 164°, past the last measured point at 160°.

# %%
with open('pbso4_pawley_intensities.txt', 'w') as file:
    file.write('h k l F2 su\n')
    for row in lab.extracted_intensities:
        hkl = f'{row.index_h} {row.index_k} {row.index_l}'
        # An intensity held at zero has no s.u.
        su = '' if row.f_squared_su is None else f' {row.f_squared_su:.2f}'
        file.write(f'{hkl} {row.f_squared:.2f}{su}\n')
lines = open('pbso4_pawley_intensities.txt').read().splitlines()
print('\n'.join(lines[:6]))
print('\n'.join(line for line in lines if line.startswith(('1 0 1 ', '1 2 1 '))))
print(len(lines) - 1, 'rows,', sum(1 for line in lines[1:] if len(line.split()) == 4), 'without an s.u.')
# The reflections table lists only the reflections the calculated pattern reaches
print(len(lab.refln.two_theta), 'rows in the reflections table, the last at 2θ', round(max(lab.refln.two_theta), 2))

# %% [markdown]
# ## Result
#
# - Le Bail, LBCO: **Success**, reduced χ² 1.41, Rwp 7.54 %, 30 extracted intensities without an s.u.; 1 1 1 has F² 4.380 and 2 0 0 has 6.366.
# - Pawley, PbSO₄: **Success**, reduced χ² 2.20, Rwp 7.02 %, 397 extracted intensities, 52 of them held at zero. 1 0 1 has F² 464.54 with an s.u. of 18.36 (465 and 19 in the saved project).
# - `pbso4_pawley_intensities.txt` holds a header and 397 rows, written by the Python or command-line version.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.14. Ikeda-Carpenter profile](https://easydiffraction.org/python/tutorials/lessons/3.14/)
