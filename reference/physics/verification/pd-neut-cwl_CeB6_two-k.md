Canonical page: https://easydiffraction.org/physics/verification/pd-neut-cwl_CeB6_two-k/

<div class="ed-tutorial-buttons ed-verification-buttons" markdown>
[:simple-googlecolab: Open in Google Colab](https://colab.research.google.com/github/enhantica/edi-sites/blob/deploy-docs/assets/verification/pd-neut-cwl_CeB6_two-k.ipynb){ .md-button .ed-tutorial-button target="_blank" rel="noopener" }
[:fa5-download: Download Notebook](https://easydiffraction.org/assets/verification/pd-neut-cwl_CeB6_two-k.ipynb){ .md-button .ed-tutorial-button download }
[:fa5-download: FullProf files](https://easydiffraction.org/assets/verification/pd-neut-cwl_CeB6_two-k-fullprof.zip){ .md-button .ed-tutorial-button download }
</div>

# CeB₆, magnetic order

<p class="ed-verification-tags"><a class="ed-tag ed-tag--type" data-ed-tag="sampleForm" data-ed-token="powder" href="../../user-guide/glossary/#powder-diffraction" title="Powder diffraction">pd</a> <a class="ed-tag ed-tag--type" data-ed-tag="probe" data-ed-token="neutron" href="../../user-guide/glossary/#neutron-diffraction" title="Neutron diffraction">neut</a> <a class="ed-tag ed-tag--type" data-ed-tag="beamMode" data-ed-token="constant wavelength" href="../../user-guide/glossary/#constant-wavelength" title="Constant wavelength">cwl</a> <span class="ed-agreement ed-agreement--close">≈ close to FullProf</span></p>

The magnetic peaks of CeB<sub>6</sub>, whose order has two propagation vectors. FullProf describes it with Fourier waves on the cubic cell, EasyDiffraction with symmetry modes of a magnetic space group. Both use the moments of FullProf's own fit, and nothing is fitted here. FullProf's Ce<sup>3+</sup> form factor is up to 1.6 % lower, so the peaks differ more towards high angle.

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>1.34 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>0.94 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>1.0127</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over 2θ 6.05° to 63.95°: the points FullProf calculated, less its excluded regions.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-cwl_CeB6_two-k-1.html"></iframe>
</div>

## What was compared

| Quantity | EasyDiffraction | FullProf |
| --- | --- | --- |
| Order | Two symmetry modes in P_abam (BNS 55.360) | Four Fourier waves |
| Propagation vectors | (¼, ¼, 0) and (¼, ¼, ½) | Same |
| Moments | 0.302 and 0.383 μB along y, opposite along x | Rx = 0.302 and 0.383 |
| Form factor | Ce<sup>3+</sup> ⟨j0⟩ (P. J. Brown) | Its own table, JCE3 |
| Peak shape | Pseudo-Voigt with Bérar–Baldinozzi asymmetry | Npr 5 |
