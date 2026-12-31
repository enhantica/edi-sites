Canonical page: https://easydiffraction.org/physics/verification/pd-neut-tof_Si_combined/

<div class="ed-tutorial-buttons ed-verification-buttons" markdown>
[:simple-googlecolab: Open in Google Colab](https://colab.research.google.com/github/enhantica/edi-sites/blob/deploy-docs/assets/verification/pd-neut-tof_Si_combined.ipynb){ .md-button .ed-tutorial-button target="_blank" rel="noopener" }
[:fa5-download: Download Notebook](https://easydiffraction.org/assets/verification/pd-neut-tof_Si_combined.ipynb){ .md-button .ed-tutorial-button download }
[:fa5-download: FullProf files](https://easydiffraction.org/assets/verification/pd-neut-tof_Si_combined-fullprof.zip){ .md-button .ed-tutorial-button download }
</div>

# Si, size and strain

<p class="ed-verification-tags"><a class="ed-tag ed-tag--type" data-ed-tag="sampleForm" data-ed-token="powder" href="../../user-guide/glossary/#powder-diffraction" title="Powder diffraction">pd</a> <a class="ed-tag ed-tag--type" data-ed-tag="probe" data-ed-token="neutron" href="../../user-guide/glossary/#neutron-diffraction" title="Neutron diffraction">neut</a> <a class="ed-tag ed-tag--type ed-tag--outlined" data-ed-tag="beamMode" data-ed-token="time-of-flight" href="../../user-guide/glossary/#time-of-flight" title="Time of flight">tof</a> <span class="ed-agreement ed-agreement--yes">✓ agrees with FullProf</span></p>

Silicon on a backscattering bank with the Jorgensen–Von Dreele profile and isotropic size and strain broadening. Every value is the one in FullProf's input and nothing is fitted.

<div class="ed-verification-numbers" markdown="0"><div class="ed-verification-number"><strong>0.07 %</strong><span>profile difference</span></div><div class="ed-verification-number"><strong>0.07 %</strong><span>largest point difference</span></div><div class="ed-verification-number"><strong>1.0012</strong><span>ratio of areas</span></div></div>

<p class="ed-verification-range">Compared over TOF 3,000 µs to 28,995 µs: the points FullProf calculated, less its excluded regions.</p>
<div class="ed-notebook-output ed-verification-chart" markdown="0">
<iframe style="width: 100%; height: 480px; border: none" onload="(f=&gt;{const d=f.contentDocument;if(!d)return;const r=()=&gt;{f.style.height=Math.ceil(d.body.getBoundingClientRect().height)+'px'};r();new ResizeObserver(r).observe(d.body)})(this)" loading="lazy" src="../../../assets/verification/views/pd-neut-tof_Si_combined-1.html"></iframe>
</div>

## What was compared

| Quantity | EasyDiffraction | FullProf |
| --- | --- | --- |
| Peak shape | Jorgensen–Von Dreele (exponentials ⊗ pseudo-Voigt) | Npr 9 |
| Size | Gaussian 20 and Lorentzian 2 | Iso-GSize, Iso-LorSize |
| Strain | Gaussian 5 and Lorentzian 1 | Iso-GStrain, Iso-LorStrain |
| Excluded regions | 9,000 to 10,000 µs and 16,000 to 18,000 µs | Same |
| Calibration | Offset, linear and quadratic d to TOF | Zero, Dtt1, Dtt2 |
