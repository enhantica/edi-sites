Canonical page: https://easydiffraction.org/physics/verification/pd-neut-tof_peak-shapes/

<div class="ed-tutorial-buttons ed-verification-buttons" markdown>
[:simple-googlecolab: Open in Google Colab](https://colab.research.google.com/github/enhantica/edi-sites/blob/deploy-docs/assets/verification/pd-neut-tof_peak-shapes.ipynb){ .md-button .ed-tutorial-button target="_blank" rel="noopener" }
[:fa5-download: Download Notebook](https://easydiffraction.org/assets/verification/pd-neut-tof_peak-shapes.ipynb){ .md-button .ed-tutorial-button download }
[:fa5-download: FullProf files](https://easydiffraction.org/assets/verification/pd-neut-tof_peak-shapes-fullprof.zip){ .md-button .ed-tutorial-button download }
</div>

# Other peak shapes

<p class="ed-verification-tags"><a class="ed-tag ed-tag--type" data-ed-tag="sampleForm" data-ed-token="powder" href="../../user-guide/glossary/#powder-diffraction" title="Powder diffraction">pd</a> <a class="ed-tag ed-tag--type" data-ed-tag="probe" data-ed-token="neutron" href="../../user-guide/glossary/#neutron-diffraction" title="Neutron diffraction">neut</a> <a class="ed-tag ed-tag--type ed-tag--outlined" data-ed-tag="beamMode" data-ed-token="time-of-flight" href="../../user-guide/glossary/#time-of-flight" title="Time of flight">tof</a> <span class="ed-agreement ed-agreement--yes">✓ agrees with FullProf</span></p>

The two time-of-flight peak shapes without a Jorgensen–Von Dreele profile, each on its own pattern. Every value comes from the FullProf project and nothing is fitted.

## Pseudo-Voigt, ferrite

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>0.03 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>0.03 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>1.0001</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over TOF 40,158 µs to 129,986 µs: the points FullProf calculated, less its excluded regions.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-tof_peak-shapes-1.html"></iframe>
</div>

## Jorgensen, silicon

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>0.09 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>0.06 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>1.0003</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over TOF 5,005 µs to 9,995 µs: the points FullProf calculated, less its excluded regions.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-tof_peak-shapes-2.html"></iframe>
</div>

## What was compared

| Quantity | EasyDiffraction | FullProf |
| --- | --- | --- |
| Ferrite | Pseudo-Voigt, σ and γ widths | Npr 7 |
| Silicon | Jorgensen (exponentials ⊗ Gaussian) | Npr 9, γ = 0 |
| Scattering lengths | Sears 1992 | Sears 1992 |
