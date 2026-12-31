Canonical page: https://easydiffraction.org/physics/verification/pd-neut-cwl_LaB6_combined/

<div class="ed-tutorial-buttons ed-verification-buttons" markdown>
[:simple-googlecolab: Open in Google Colab](https://colab.research.google.com/github/enhantica/edi-sites/blob/deploy-docs/assets/verification/pd-neut-cwl_LaB6_combined.ipynb){ .md-button .ed-tutorial-button target="_blank" rel="noopener" }
[:fa5-download: Download Notebook](https://easydiffraction.org/assets/verification/pd-neut-cwl_LaB6_combined.ipynb){ .md-button .ed-tutorial-button download }
[:fa5-download: FullProf files](https://easydiffraction.org/assets/verification/pd-neut-cwl_LaB6_combined-fullprof.zip){ .md-button .ed-tutorial-button download }
</div>

# LaB₆, all corrections

<p class="ed-verification-tags"><a class="ed-tag ed-tag--type" data-ed-tag="sampleForm" data-ed-token="powder" href="../../user-guide/glossary/#powder-diffraction" title="Powder diffraction">pd</a> <a class="ed-tag ed-tag--type" data-ed-tag="probe" data-ed-token="neutron" href="../../user-guide/glossary/#neutron-diffraction" title="Neutron diffraction">neut</a> <a class="ed-tag ed-tag--type" data-ed-tag="beamMode" data-ed-token="constant wavelength" href="../../user-guide/glossary/#constant-wavelength" title="Constant wavelength">cwl</a> <span class="ed-agreement ed-agreement--no">✗ differs from FullProf</span></p>

LaB<sub>6</sub> with <sup>11</sup>B, calculated with every constant-wavelength correction at once. Every value is the one in FullProf's input and nothing is fitted. The programs integrate the axial-divergence asymmetry differently, FullProf with its own quadrature and a cutoff near the peak centre. Without the asymmetry the two agree to 0.03 %.

## Every correction

!!! warning "Differs from FullProf, as expected"

    FullProf integrates the axial-divergence asymmetry with its own quadrature and a cutoff near the peak centre. Without the asymmetry the two programs agree, as the second comparison shows.

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>2.67 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>2.27 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>0.9999</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over 2θ 10.00° to 163.95°: the points FullProf calculated, less its excluded regions. FullProf writes only the background at the end of its range (2θ 164°), so that point is left out.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-cwl_LaB6_combined-1.html"></iframe>
</div>

## Without the asymmetry

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>0.02 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>0.01 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>0.9998</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over 2θ 10.00° to 163.95°: the points FullProf calculated, less its excluded regions. FullProf writes only the background at the end of its range (2θ 164°), so that point is left out.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-cwl_LaB6_combined-2.html"></iframe>
</div>

## What was compared

| Quantity | EasyDiffraction | FullProf |
| --- | --- | --- |
| Peak shape | TCH pseudo-Voigt, U V W X Y, cutoff 30 widths | Npr 7, Wdt = 30 |
| Asymmetry | Finger–Cox–Jephcoat, S/L = D/L = 0.08 | S_L = D_L = 0.08 |
| Preferred orientation | March–Dollase along [0 0 1], r = 1.2, random fraction 0.3 | Nor = 1, Pref1 = 1.2, Pref2 = 0.3 |
| Absorption | Hewat cylinder, μR = 0.7 | muR = 0.7 |
| Isotope | <sup>11</sup>B, 6.65 fm (Sears 1992) | Additional scattering factor, 6.65 fm |
| Displacements | β tensor per site, B anisotropic | β11 to β23 |
