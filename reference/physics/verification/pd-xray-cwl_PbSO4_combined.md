Canonical page: https://easydiffraction.org/physics/verification/pd-xray-cwl_PbSO4_combined/

<div class="ed-tutorial-buttons ed-verification-buttons" markdown>
[:simple-googlecolab: Open in Google Colab](https://colab.research.google.com/github/enhantica/edi-sites/blob/deploy-docs/assets/verification/pd-xray-cwl_PbSO4_combined.ipynb){ .md-button .ed-tutorial-button target="_blank" rel="noopener" }
[:fa5-download: Download Notebook](https://easydiffraction.org/assets/verification/pd-xray-cwl_PbSO4_combined.ipynb){ .md-button .ed-tutorial-button download }
[:fa5-download: FullProf files](https://easydiffraction.org/assets/verification/pd-xray-cwl_PbSO4_combined-fullprof.zip){ .md-button .ed-tutorial-button download }
</div>

# PbSO₄, laboratory source

<p class="ed-verification-tags"><a class="ed-tag ed-tag--type" data-ed-tag="sampleForm" data-ed-token="powder" href="../../user-guide/glossary/#powder-diffraction" title="Powder diffraction">pd</a> <a class="ed-tag ed-tag--type ed-tag--outlined" data-ed-tag="probe" data-ed-token="xray" href="../../user-guide/glossary/#x-ray-diffraction" title="X-ray diffraction">xray</a> <a class="ed-tag ed-tag--type" data-ed-tag="beamMode" data-ed-token="constant wavelength" href="../../user-guide/glossary/#constant-wavelength" title="Constant wavelength">cwl</a> <span class="ed-agreement ed-agreement--yes">✓ agrees with FullProf</span></p>

Anglesite with the Cu Kα doublet, a monochromator, an absorbing cylinder and asymmetric peaks at once. Every value is the one in FullProf's input and nothing is fitted. FullProf's asymmetry coefficients mean something else than EasyDiffraction's, so they are converted. They are those of the YAlO<sub>3</sub> and Al<sub>2</sub>O<sub>3</sub> page: the round robin's own were fitted with another peak shape, and with this one they make some calculated peaks negative above 145°.

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>0.03 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>0.01 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>0.9998</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over 2θ 10.00° to 153.97°: the points FullProf calculated, less its excluded regions. FullProf writes only the background at the end of its range (2θ 154°), so that point is left out.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-xray-cwl_PbSO4_combined-1.html"></iframe>
</div>

## What was compared

| Quantity | EasyDiffraction | FullProf |
| --- | --- | --- |
| Form factors | International Tables, 4 Gaussians (it1992) | Same |
| Dispersion | Sasaki 1989 | FullProf's lab-line table |
| Wavelengths | 1.54056 Å and 1.54440 Å, ratio 0.5 | Lambda1, Lambda2, Ratio |
| Polarization | K = 0.5, 2θ<sub>m</sub> = 26.565°, twice the scale | Cthm = 0.8 |
| Absorption | Hewat cylinder, μR = 0.9 | muR = 0.9 |
| Peak shape | Pseudo-Voigt, one width and one mixing | Npr 5 |
| Asymmetry | Bérar–Baldinozzi, four converted coefficients | Asy1 to Asy4 |
