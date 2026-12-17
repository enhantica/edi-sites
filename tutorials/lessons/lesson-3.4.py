"""3.4. Fit quality and the report."""
# %% [markdown]
# # 3.4. Fit quality and the report
#
# Level Beginner.
#
# Other interfaces: [App](https://easydiffraction.org/application/tutorials/lessons/3.4/) · [Command line](https://easydiffraction.org/cli/tutorials/lessons/3.4/)
#
# **Before this** [3.3. Your first fit](https://easydiffraction.org/python/tutorials/lessons/3.3/)
#
# ## What you will learn
#
# - Read reduced χ², R factors and standard uncertainties.
# - Save the report as HTML and CIF in every interface, and as PDF in the app.
# - Match the CIF report's fitted values and s.u. with the report.

# %% [markdown]
# ## Starting state
#
# Use `lbco_hrpt_fitted`, the folder you saved in lesson 3.3. If you have no copy here, download [the saved 3.3 project](https://easydiffraction.org/assets/lessons/lbco_hrpt_fitted.zip) and extract its folder. For Python or the command line, put the folder beside this notebook or in a new working directory for this lesson. The project already contains the fit and the La/Ba displacement tie.
#
# - Case `pd-neut-cwl_lbco-hrpt`: `analysis/analysis.edi`, `experiments/hrpt.edi`, `project.edi`, `structures/lbco.edi`

# %% [markdown]
# ## Steps

# %%
import easydiffraction as edi

# %% [markdown]
# <a id="step-01"></a>1. Open the fitted LBCO project from lesson 3.3. The saved fit used 15 free parameters and ended at reduced χ² 1.30. Work in a copy to keep the original fitted folder and its reports available for lesson 3.5.

# %%
from pathlib import Path

project = edi.Project.load('lbco_hrpt_fitted')
project.save_as('lbco_report')
analysis = Path('lbco_report/analysis/analysis.edi').read_text(encoding='utf-8')
fit = dict(line.split(maxsplit=1) for line in analysis.splitlines() if line.startswith('_fit_result.'))
assert fit['_fit_result.success'] == 'true'
assert int(fit['_fit_result.n_free_parameters']) == 15
assert abs(float(fit['_fit_result.reduced_chi_square']) - 1.30) < 0.02


# %% [markdown]
# <a id="step-02"></a>2. Inspect reduced χ². In the fit result table, the **Overall status** row reads **Success** and **Goodness-of-fit (reduced χ²)** reads 1.30. A value close to 1 means the model fits the data within their uncertainties. In a notebook, the table loads its library from the web, so it needs a network connection and a notebook that shows HTML output, such as JupyterLab.

# %%
project.display.fit.results()
print(f'Reduced χ²: {float(fit["_fit_result.reduced_chi_square"]):.2f}')

# %% [markdown]
# <a id="step-03"></a>3. Inspect Rwp. Rwp, the weighted profile R factor, compares the calculated pattern with the measured one, point by point, weighted by the measured uncertainties. Here it is 7.23 %; the lower, the closer the fit.

# %%
print(f'Rwp: {float(fit["_fit_result.prof_wr_factor"]):.2%}')

# %% [markdown]
# <a id="step-04"></a>4. Inspect one standard uncertainty. The standard uncertainty (s.u.) says how well the data fix a fitted value: La B iso is 0.515 Å² with an s.u. of 0.028 Å². The saved file and the CIF write it as 0.515(28), the s.u. in units of the last digit.

# %%
biso_la = project.structures['lbco'].atom_sites['La'].adp_iso
print(f'B iso of La: {biso_la.value:.3f} ± {biso_la.uncertainty:.3f} Å²')

# %% [markdown]
# <a id="step-05"></a>5. Open the Report page or look at the report settings. In Python, the project's report settings list the formats: by default only HTML is ticked. On the command line, the project's `reports` folder holds the settings and the saved reports; it is empty until a report is saved.

# %%
report = project.report
print(f'HTML: {report.html}, PDF: {report.pdf}, CIF: {report.cif}')

# %% [markdown]
# <a id="step-06"></a>6. Select HTML output. HTML is ticked by default, so this step changes nothing in the report. It shows where the setting lives: step 8 adds CIF beside it.

# %%
report.html = True
print(f'HTML: {report.html}')

# %% [markdown]
# <a id="step-07"></a>7. Select PDF output. Only the app writes the PDF. In Python, save the fitted project with `project.save()` first: it writes to the `lbco_report` copy of step 1. The command line has saved it in `lbco` already. Then, in the app, open the **Project** page, press **Load project** under **Project**, choose **Open project folder…** and pick that folder, `lbco_report` or `lbco`. On the **Report** page, tick **PDF** under **Export** and press **Save report**. *Not available in the Python version.*

# %% [markdown]
# <a id="step-08"></a>8. Select CIF output.

# %%
report.cif = True
print(f'HTML: {report.html}, CIF: {report.cif}')

# %% [markdown]
# <a id="step-09"></a>9. Save the report with chart libraries embedded.

# %%
written = report.save(offline=True)
for path in written:
    print(path.name)

# %% [markdown]
# <a id="step-10"></a>10. Open the HTML file. Open the saved HTML file in a web browser: neither the notebook nor the terminal opens it for you. The chart libraries are inside the file, so it opens without a network connection. The next two steps find in that file what the page shows.

# %%
html_path = next(path for path in written if path.suffix == '.html')
print(f'Open this file in a web browser: {html_path.resolve()}')
report_html = html_path.read_text(encoding='utf-8')
print(f'{len(report_html):,} characters')

# %% [markdown]
# <a id="step-11"></a>11. Find the agreement statistics in the report. In the browser, section **2. Analysis** follows the project summary at the top. Its **Fit result** table lists **Overall status** Success, reduced χ² 1.30 and Rwp 7.23 %.

# %%
import re

# The Fit result table of section 2. Analysis, read from the saved file
pattern = r'"label":"(Overall status|Reduced χ²|Rwp)","text":"([^"]*)"'
for label, text in re.findall(pattern, report_html):
    print(f'{label}: {text}')

# %% [markdown]
# <a id="step-12"></a>12. Find the fitted pattern in the report. In the browser, under **Experiments**, the chart shows the measured and calculated patterns, with the residual, measured minus calculated, in the panel below. The line above the chart reads Rwp 7.23 % and reduced χ² 1.30.

# %%
# The line above the report's pattern chart, read from the saved file
for title in sorted(set(re.findall(r'"title":"(Rwp[^"]*)"', report_html))):
    print(title)

# %% [markdown]
# <a id="step-13"></a>13. Open the saved CIF and match its fitted values with the report. In the report preview or exported HTML, find **Structures → lbco**. In **Atom sites**, compare the La B iso with the CIF value 0.52(3) Å². In **Cell**, compare a with the CIF value 3.89079(4) Å. The number in brackets is the standard uncertainty in units of the last digit.

# %%
report_cif = next(path for path in written if path.suffix == '.cif').read_text(encoding='utf-8')
wanted = ('_edi_fit_result.reduced_chi_square ', '_edi_fit_result.prof_wr_factor ', '_cell.length_a ', 'La ', 'Ba ', 'O ')
for line in report_cif.splitlines():
    if line.startswith(wanted):
        print(line)
cell_a = project.structures['lbco'].cell.length_a
print(f'Cell a in the project: {cell_a.value:.5f} ± {cell_a.uncertainty:.5f} Å')

# %% [markdown]
# ## Result
#
# - The fit of step 1 ends with **Success**, reduced χ² 1.30 and Rwp 7.23 %, with 15 free parameters.
# - The saved analysis file gives `_fit_result.reduced_chi_square 1.29685` and `_fit_result.prof_wr_factor 0.0722913`.
# - The saved structure gives the La row `La La 0 0 0 a 1 0.5 0.515(28) Biso`: B iso 0.515 Å², s.u. 0.028 Å².
# - The HTML report, `reports/pd-neut-cwl_lbco-hrpt.html` in the project folder, shows the same Rwp and reduced χ² above its pattern chart and in its **Fit result** table.
# - The CIF report, `reports/pd-neut-cwl_lbco-hrpt.cif`, gives `_cell.length_a 3.89079(4)` and La `B_iso_or_equiv` 0.52(3), as the report's **Cell** and **Atom sites** tables.
# - A rerun on another computer can differ by 1 in the last digit shown. Numbers of parameters, points and rows match exactly.

# %% [markdown]
# ## Next
#
# [3.5. Correlations and ties](https://easydiffraction.org/python/tutorials/lessons/3.5/)
