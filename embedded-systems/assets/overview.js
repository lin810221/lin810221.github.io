(() => {
  'use strict';
  const number = new Intl.NumberFormat('zh-TW', {maximumFractionDigits: 4});
  const stateLabel = pressed => pressed ? '按下' : '放開';

  function debounceRows(threshold) {
    let since = 0;
    let candidate = false;
    let stable = false;
    return [[0, false], [3, true], [6, false], [9, true], [14, true], [19, true],
            [28, true], [29, true], [39, true], [40, true]].map(([ms, raw]) => {
      if (raw !== candidate) {
        candidate = raw;
        since = ms;
      }
      const confirmed = raw !== stable && ms - since >= threshold;
      if (confirmed) stable = raw;
      return [ms, stateLabel(raw), ms - since, stateLabel(stable), confirmed && stable ? '新按壓' : '—'];
    });
  }

  function timingRows(resume) {
    const period = 100;
    let deadline = period;
    let sequence = 0;
    return [100, 200, resume, Math.ceil(resume / period) * period].map(ms => {
      if (ms < deadline) return [ms, '—', 0, deadline];
      const skipped = Math.floor((ms - deadline) / period);
      sequence += skipped + 1;
      deadline += (skipped + 1) * period;
      return [ms, sequence, skipped, deadline];
    });
  }

  function tableRows(rows) {
    return rows.map(row => `<tr>${row.map(item => `<td>${item}</td>`).join('')}</tr>`).join('');
  }

  window.renderCourseOverview = ({course, saved, main, toc, footer, escapeHTML}) => {
    const unit = course.lessons.find(lesson => lesson.id === saved.last) || course.lessons[0];
    const roadmap = course.groups.map(group => {
      const units = course.lessons.filter(lesson => lesson.group === group.id);
      return `<li><a class="embedded-module" href="#${units[0].id}"><span class="mono">${group.number}</span><span><strong>${escapeHTML(group.title)}</strong><small>${escapeHTML(group.description)}</small></span><span aria-hidden="true">↗</span></a></li>`;
    }).join('');
    main.innerHTML = `
<section class="course-hero embedded-hero" id="intro">
  <div><div class="eyebrow">EMBEDDED SYSTEMS <span>／ RP2040</span></div>
  <h1>嵌入式系統<br>與微控制器<span class="hero-period">.</span></h1>
  <p class="hero-description">從暫存器、計時器與周邊出發，做出能採樣、記錄並回報故障的裝置。先以可重播的輸入驗證，再上板量測。</p>
  <div class="hero-meta"><span><b>${course.groups.length}</b> 章</span><span><b>${course.lessons.length}</b> 個單元</span><span><b>${course.visuals.length}</b> 張圖解</span><span><b>3</b> 項無板實驗</span></div>
  <div class="hero-actions"><a class="primary-button" href="#${unit.id}">${unit.id === saved.last ? '繼續學習' : '從第一單元開始'} <span aria-hidden="true">↗</span></a><a class="text-link" href="#overview/labs">操作無板實驗 ↓</a></div></div>
  <img class="embedded-hero-art" src="../assets/course-icons/embedded-systems.svg" alt="微控制器由感測輸入、記憶體與串列輸出構成">
</section>
<section class="embedded-block" id="roadmap"><h2>學習路線</h2><ol class="embedded-roadmap">${roadmap}</ol></section>
<section class="embedded-block" id="labs"><h2>無板時序實驗</h2><div class="embedded-labs">
  <section class="embedded-lab" aria-labelledby="debounce-title"><h3 id="debounce-title">按鍵去彈跳</h3><p>改變穩定門檻，找出哪一筆樣本確認按下。這組輸入在第 9 毫秒之後維持按下。</p>
    <label>穩定門檻 <select id="debounce-ms"><option value="5">5 毫秒</option><option value="10">10 毫秒</option><option value="20" selected>20 毫秒</option><option value="30">30 毫秒</option></select></label>
    <p class="lab-output" id="debounce-status" role="status"></p>
    <div class="lab-table"><table><caption class="sr-only">按鍵去彈跳實驗資料</caption><thead><tr><th scope="col">時間（ms）</th><th scope="col">原始值</th><th scope="col">候選（ms）</th><th scope="col">穩定值</th><th scope="col">事件</th></tr></thead><tbody id="debounce-rows"></tbody></table></div>
  </section>
  <section class="embedded-lab" aria-labelledby="timing-title"><h3 id="timing-title">採樣期限與跳期</h3><p>採樣週期為 100 毫秒。第二筆取完後，讓主迴圈延後恢復，觀察記錄器如何計入已錯過的期限。</p>
    <label>恢復時間 <select id="loop-resume"><option value="315">315 毫秒</option><option value="455">455 毫秒</option><option value="550" selected>550 毫秒</option><option value="725">725 毫秒</option></select></label>
    <p class="lab-output" id="timing-status" role="status"></p>
    <div class="lab-table"><table><caption class="sr-only">採樣期限實驗資料</caption><thead><tr><th scope="col">實際時刻（ms）</th><th scope="col">樣本序號</th><th scope="col">跳期</th><th scope="col">下個期限（ms）</th></tr></thead><tbody id="timing-rows"></tbody></table></div>
  </section>
  <section class="embedded-lab" aria-labelledby="adc-title"><h3 id="adc-title">理想 ADC 量化</h3><p>固定參考為 3.3 伏特。調整輸入與位元數，看電壓落在哪個量化區間。低位元選項用來展示階梯，RP2040 的輸出為 12 位元。</p>
    <label>位元數 <select id="adc-bits"><option value="2">2 位元</option><option value="8">8 位元</option><option value="12" selected>12 位元</option></select></label>
    <label class="adc-input">輸入（mV） <input id="adc-voltage" type="range" min="0" max="3300" value="1650" step="1" aria-describedby="adc-result"></label>
    <p id="adc-result" class="lab-output" role="status"></p>
  </section>
</div></section>
<section class="embedded-block" id="downloads"><h2>下載教材</h2><p>範例包含 Python 無板重播、測試及 Pico C 工程。學習包含圖解與驗收學習單。</p>
  <div class="hero-actions"><a class="secondary-button" href="examples.zip" download>下載範例包 ↓</a><a class="secondary-button" href="study-pack.zip" download>下載學習包 ↓</a><a class="text-link" href="examples/README.md">建置與接線說明 ↗</a></div>
</section>${footer}`;
    toc.innerHTML = '<h2 class="toc-label">本頁導覽</h2><div class="toc-links"><a href="#overview/intro">課程簡介</a><a href="#overview/roadmap">學習路線</a><a href="#overview/labs">無板時序實驗</a><a href="#overview/downloads">下載教材</a></div>';

    const debounce = main.querySelector('#debounce-ms');
    const loop = main.querySelector('#loop-resume');
    const bits = main.querySelector('#adc-bits');
    const voltage = main.querySelector('#adc-voltage');
    const updateDebounce = () => {
      const rows = debounceRows(Number(debounce.value || 20));
      main.querySelector('#debounce-rows').innerHTML = tableRows(rows);
      const event = rows.find(row => row[4] === '新按壓');
      main.querySelector('#debounce-status').textContent = event
        ? `在 ${event[0]} 毫秒確認一次按下。` : '本段還未確認按下。';
    };
    const updateTiming = () => {
      const rows = timingRows(Number(loop.value || 550));
      main.querySelector('#timing-rows').innerHTML = tableRows(rows);
      main.querySelector('#timing-status').textContent = `恢復時跳過 ${rows[2][2]} 個期限，只採一筆新樣本。`;
    };
    const updateADC = () => {
      const input = Number(voltage.value);
      const bins = 2 ** Number(bits.value || 12);
      const step = 3300 / bins;
      const code = Math.min(bins - 1, Math.floor(input * bins / 3300));
      main.querySelector('#adc-result').textContent = `輸入 ${input} mV，輸出碼 ${code}／${bins - 1}，每階 ${number.format(step)} mV。`;
    };
    debounce.addEventListener('change', updateDebounce);
    loop.addEventListener('change', updateTiming);
    bits.addEventListener('change', updateADC);
    voltage.addEventListener('input', updateADC);
    updateDebounce();
    updateTiming();
    updateADC();
  };
  window.renderCourseOverview.courseSlug = 'embedded-systems';
})();
