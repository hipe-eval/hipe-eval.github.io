---
layout: hipe
title: About
nav_id: about
---

<div class="content-wrap">

<h2>HIPE-eval</h2>

<p>
  HIPE-eval is a series of shared-task evaluation campaigns on the processing
  of historical documents. It addresses the gap between off-the-shelf NLP, trained
  on contemporary text, and the conditions of historical material: OCR noise,
  shifting orthography and vocabulary, named entity ambiguity across languages and
  centuries, and scarce annotated data. Dedicated evaluation frameworks for these
  conditions have until recently been largely lacking.
</p>

<p>
  The series began in 2020 with <em>CLEF HIPE 2020</em>, the first evaluation campaign
  on named entity recognition and linking on historical newspapers, in English, French,
  and German. It was followed in 2022 by <em>HIPE 2022</em>, an extended edition covering
  five languages and multiple datasets with diverse annotation schemas. In 2026, two
  shared tasks run in parallel: <em>HIPE 2026</em> on person–place relation extraction
  in multilingual historical newspapers (at CLEF 2026), and <em>HIPE-OCRepair 2026</em>
  on multilingual OCR post-correction (at ICDAR 2026).
</p>

<p>
  Across all editions, datasets, scorers, and result archives are publicly released
  to lower the barrier for new participants and to support reproducible research on
  historical text.
</p>

<p>
  HIPE-eval is developed in the context of the
  <a href="https://impresso-project.ch">Impresso project</a> — Media Monitoring of the Past —
  spanning Impresso phase 1 (HIPE 2020) and phase 2 (HIPE 2022, HIPE 2026, HIPE-OCRepair 2026).
</p>

<h2>Organizers</h2>

<p>HIPE-eval is a collaborative effort. Below are the people who contributed to each edition.</p>

<h3>HIPE-OCRepair-2026</h3>

<div class="organizers-grid">
  <span class="org-name">Emanuela Boros</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Simon Clematide</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Maud Ehrmann</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Andrianos Michail</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Juri Opitz</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Florian Wagner</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>
</div>

<h3>HIPE-2026</h3>

<div class="organizers-grid">
  <span class="org-name">Juri Opitz</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Maud Ehrmann</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Simon Clematide</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Matteo Romanello</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Emanuela Boros</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Andrianos Michail</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Corina Raclé</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>
</div>

<h3>HIPE-2022</h3>

<div class="organizers-grid">
  <span class="org-name">Maud Ehrmann</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Matteo Romanello</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Simon Clematide</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Antoine Doucet</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>
</div>

<h3>HIPE-2020</h3>

<div class="organizers-grid">
  <span class="org-name">Maud Ehrmann</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Matteo Romanello</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>

  <span class="org-name">Simon Clematide</span>
  <span class="org-role">PLACEHOLDER_ROLE<!-- To be filled in manually --></span>
</div>

<h2>How to cite</h2>

<p>
  If you use HIPE-eval data, tools, or results in your research, please cite the
  relevant overview paper(s), listed on the
  <a href="{{ '/publications' | relative_url }}">Publications</a> page.
</p>

<h2 id="contact">Contact</h2>

<p>For questions about the HIPE-eval series, contact the organizers:</p>

<p>Maud Ehrmann · Simon Clematide · Matteo Romanello</p>

<p>
  For technical issues, open an issue on the
  <a href="https://github.com/hipe-eval">HIPE-eval GitHub organisation</a>.
</p>

<h2>Acknowledgements</h2>

<p>
  <img src="{{ '/assets/images/impresso-logo.png' | relative_url }}" alt="Impresso project" style="max-width:140px; margin:0.5rem 0;">
</p>

<p>
  HIPE-eval is developed in the context of the
  <a href="https://impresso-project.ch">Impresso project</a> —
  Media Monitoring of the Past, funded by the Swiss National Science Foundation (SNSF)
  under grants PLACEHOLDER_GRANT_1 and PLACEHOLDER_GRANT_2.
</p>

</div>

<script>
  (function () {
    document.querySelectorAll('.bibtex-toggle').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var block = btn.closest('.paper-entry').querySelector('.bibtex-block');
        if (!block) return;
        var open = block.classList.toggle('is-open');
        btn.textContent = open ? 'BibTeX ▴' : 'BibTeX ▾';
      });
    });
  })();
</script>
