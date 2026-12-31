Canonical page: https://easydiffraction.org/physics/verification/pd-neut-cwl_YAP-Al2O3_combined/

<div class="ed-tutorial-buttons ed-verification-buttons" markdown>
[:simple-googlecolab: Open in Google Colab](https://colab.research.google.com/github/enhantica/edi-sites/blob/deploy-docs/assets/verification/pd-neut-cwl_YAP-Al2O3_combined.ipynb){ .md-button .ed-tutorial-button target="_blank" rel="noopener" }
[:fa5-download: Download Notebook](https://easydiffraction.org/assets/verification/pd-neut-cwl_YAP-Al2O3_combined.ipynb){ .md-button .ed-tutorial-button download }
[:fa5-download: FullProf files](https://easydiffraction.org/assets/verification/pd-neut-cwl_YAP-Al2O3_combined-fullprof.zip){ .md-button .ed-tutorial-button download }
</div>

# YAlO₃ and Al₂O₃, two phases

<p class="ed-verification-tags"><a class="ed-tag ed-tag--type" data-ed-tag="sampleForm" data-ed-token="powder" href="../../user-guide/glossary/#powder-diffraction" title="Powder diffraction">pd</a> <a class="ed-tag ed-tag--type" data-ed-tag="probe" data-ed-token="neutron" href="../../user-guide/glossary/#neutron-diffraction" title="Neutron diffraction">neut</a> <a class="ed-tag ed-tag--type" data-ed-tag="beamMode" data-ed-token="constant wavelength" href="../../user-guide/glossary/#constant-wavelength" title="Constant wavelength">cwl</a> <span class="ed-agreement ed-agreement--yes">✓ agrees with FullProf</span></p>

YAlO<sub>3</sub> and corundum in one pattern, with one peak shape for both and their displacements tied by constraints. Every value is the one in FullProf's input and nothing is fitted. FullProf's asymmetry coefficients mean something else than EasyDiffraction's, so they are converted.

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>0.01 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>< 0.01 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>0.9999</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over 2θ 10.00° to 149.95°: the points FullProf calculated, less its excluded regions. FullProf writes only the background at the end of its range (2θ 150°), so that point is left out.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-cwl_YAP-Al2O3_combined-1.html"></iframe>
</div>

## What was compared

| Quantity | EasyDiffraction | FullProf |
| --- | --- | --- |
| Phases | YAlO<sub>3</sub> (P b n m) and Al<sub>2</sub>O<sub>3</sub> (R -3 c) | Same |
| Peak shape | Pseudo-Voigt, one width and one mixing for both phases | Npr 5 |
| Asymmetry | Bérar–Baldinozzi, four converted coefficients | Asy1 to Asy4 |
| Tied displacements | One B for the metal sites and one for oxygen, by four constraints | The same Biso on each site |
