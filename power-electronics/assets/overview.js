(() => {
  'use strict';
  const rows = window.BUCK_DESIGN;
  const fmt = new Intl.NumberFormat('zh-TW', {maximumFractionDigits: 3});
  const limits = {peak: 1.3, ripple: 20, sag: 160};
  const lossNames = {
    fet_conduction: 'MOSFET 導通', inductor_dcr: '電感 DCR', overlap: '高側切換重疊',
    gate_drive: '兩顆閘極驅動', control: '控制器',
  };

  function waveFigure(row) {
    const x = t => 61 + t * 249;
    const yMax = Math.max(1.3, row.peak_a) * 1.05;
    const currentY = i => 135 - (85 * i / yMax);
    const rippleMax = Math.max(...row.wave.map(point => Math.abs(point[2])));
    const voltageY = v => 211 - 35 * v / rippleMax;
    const points = (column, axis) => row.wave.map(point =>
      `${x(point[0]).toFixed(2)},${axis(point[column]).toFixed(2)}`).join(' ');
    const split = x(row.duty * 2).toFixed(2);
    return `<svg class="power-wave" viewBox="0 0 590 268" role="img" aria-label="電感電流與輸出小訊號漣波。一期兩微秒，高側導通時電感電流上升。">
      <path d="M61 48V135H559 M61 173V248H559 M61 211H559" fill="none" stroke="#4b6b85"/>
      <path d="M${split} 36V248" stroke="#87a4bc" stroke-dasharray="4 5"/>
      <polyline points="${points(1,currentY)}" fill="none" stroke="#94e4e2" stroke-width="3"/>
      <polyline points="${points(2,voltageY)}" fill="none" stroke="#f5bd84" stroke-width="3"/>
      <g fill="#c8deed" font-size="14" font-family="system-ui, sans-serif">
        <text x="61" y="23">電感電流（A）</text><text x="8" y="55">${fmt.format(yMax)}</text><text x="41" y="138">0</text>
        <text x="61" y="159">輸出漣波偏移（mV）</text><text x="8" y="180">+${fmt.format(rippleMax)}</text>
        <text x="8" y="247">−${fmt.format(rippleMax)}</text><text x="61" y="265">0</text><text x="518" y="265">2 µs</text>
        <text x="${Number(split) + 7}" y="44">高側關閉</text>
      </g></svg>`;
  }

  function checks(row) {
    const result = val => val ? '符合' : '超過';
    const hasCCM = row.ripple_bound_v !== null;
    return [
      ['電感峰值', hasCCM ? fmt.format(row.peak_a) + ' A' : '不適用', '≤ 1.3 A', hasCCM ? result(row.peak_a <= limits.peak) : '待換模型'],
      ['漣波初估上界', hasCCM ? fmt.format(row.ripple_bound_v * 1000) + ' mV' : '不適用', '≤ 20 mV', hasCCM ? result(row.ripple_bound_v * 1000 <= limits.ripple) : '待換模型'],
      ['階躍下陷初估', fmt.format(row.hold_up_drop_v * 1000) + ' mV', '≤ 160 mV', result(row.hold_up_drop_v * 1000 <= limits.sag)],
    ].map(([name, value, limit, text]) =>
      `<tr><th scope="row">${name}</th><td>${value}</td><td>${limit}</td><td>${text}</td></tr>`).join('');
  }

  window.renderCourseOverview = ({course, saved, main, toc, footer, escapeHTML}) => {
    const lesson = course.lessons.find(item => item.id === saved.last) || course.lessons[0];
    const roadmap = course.groups.map(group => {
      const first = course.lessons.find(item => item.group === group.id);
      return `<li><a href="#${first.id}"><span class="mono">${group.number}</span><span><strong>${escapeHTML(group.title)}</strong><small>${escapeHTML(group.description)}</small></span><span aria-hidden="true">↗</span></a></li>`;
    }).join('');

    main.innerHTML = `
<section class="course-hero power-hero" id="intro"><div>
  <div class="eyebrow">POWER ELECTRONICS <span>／ DC/DC</span></div>
  <h1>電力電子<br>與電源設計<span class="hero-period">.</span></h1>
  <p class="hero-description">沿電流路徑理解切換，再把理想模型、元件規格、損耗與量測變成一張電源驗收表。</p>
  <div class="hero-meta"><span><b>${course.groups.length}</b> 章</span><span><b>${course.lessons.length}</b> 個單元</span><span><b>${course.visuals.length}</b> 張圖解</span><span><b>3</b> 個互動面板</span></div>
  <div class="hero-actions"><a class="primary-button" href="#${lesson.id}">${lesson.id === saved.last ? '繼續學習' : '從第一單元開始'} ↗</a><a class="text-link" href="#overview/labs">操作降壓專題 ↓</a></div>
</div><img class="power-hero-art" src="../assets/course-icons/power-electronics.svg" alt="同步降壓以半橋開關和電感將輸入轉成受調節的電源"></section>
<section id="roadmap" class="power-section"><h2>課程章節</h2><ol class="power-roadmap">${roadmap}</ol></section>
<section id="labs" class="power-section" aria-labelledby="labs-title">
  <h2 id="labs-title">低壓 Buck 設計實驗</h2>
  <p>輸出 5 V，固定頻率 500 kHz。切換共 36 組工況，對照可用的模型與設計門檻。</p>
  <div class="power-controls" role="group" aria-label="設計工況">
    <label>輸入電壓<select id="power-vin"><option value="9">9 V</option><option value="12" selected>12 V</option><option value="15">15 V</option></select></label>
    <label>穩態負載<select id="power-current"><option value="0.3">0.3 A</option><option value="1" selected>1 A</option></select></label>
    <label>有效電感<select id="power-l"><option value="10">10 µH</option><option value="15" selected>15 µH</option><option value="22">22 µH</option></select></label>
    <label>有效電容<select id="power-c"><option value="22">22 µF</option><option value="44" selected>44 µF</option></select></label>
  </div>
  <section class="power-panel" aria-labelledby="power-wave-heading"><h3 id="power-wave-heading">切換波形與導通模式</h3>
    <p id="power-mode" class="power-status" role="status"></p><div id="power-wave"></div>
  </section>
  <div class="power-panels">
    <section class="power-panel" aria-labelledby="power-check-heading"><h3 id="power-check-heading">漣波與負載下陷</h3>
      <p>下陷以 0.3 A 到 1 A 的階躍、8 微秒電流缺口估算。穩態負載只影響週期波形。</p>
      <p id="power-outcome" class="power-status" role="status"></p>
      <div class="power-table"><table><caption class="sr-only">角落驗收結果</caption><thead><tr><th scope="col">項目</th><th scope="col">估算</th><th scope="col">門檻</th><th scope="col">判讀</th></tr></thead><tbody id="power-checks"></tbody></table></div>
    </section>
    <section class="power-panel" aria-labelledby="power-loss-heading"><h3 id="power-loss-heading">分項損耗</h3>
      <p>使用教學器件參數估算，實際熱設計還需加入磁芯、反向恢復、死區與佈線損耗。</p>
      <p id="power-efficiency" class="power-status" role="status"></p><div id="power-losses"></div>
    </section>
  </div>
</section>
<section id="downloads" class="power-section"><h2>下載與重跑</h2><p>範例包能離線重建角落報表與波形。學習包包含原創圖解、計算表與量測待辦。</p>
  <div class="hero-actions"><a class="secondary-button" href="examples.zip" download>下載運算範例 ↓</a><a class="secondary-button" href="study-pack.zip" download>下載圖解與驗收表 ↓</a><a class="text-link" href="examples/README.md">重跑說明 ↗</a></div>
</section>${footer}`;
    toc.innerHTML = '<h2 class="toc-label">本頁導覽</h2><div class="toc-links"><a href="#overview/intro">課程簡介</a><a href="#overview/roadmap">課程章節</a><a href="#overview/labs">低壓 Buck 實驗</a><a href="#overview/downloads">下載與重跑</a></div>';

    const field = id => main.querySelector('#power-' + id);
    function update() {
      const vin = Number(field('vin').value || 12);
      const current = Number(field('current').value || 1);
      const l = Number(field('l').value || 15);
      const c = Number(field('c').value || 44);
      const row = rows.find(item => item.vin === vin && item.current === current && item.l_uh === l && item.c_uf === c);
      const hasCCM = row.wave.length > 0;
      field('mode').textContent = hasCCM
        ? `為 CCM。占空 ${fmt.format(row.duty * 100)}%，電感谷值 ${fmt.format(row.valley_a)} A。`
        : `理想外推谷值 ${fmt.format(row.valley_a)} A，正向 CCM 假設失效。需依實際控制器檢查 DCM、跳脈衝或反向電流。`;
      field('wave').innerHTML = hasCCM ? waveFigure(row) : '';
      field('outcome').textContent = row.passes ? '符合本專題的初算門檻。' : '這組工況需要調整或改用其他模型。';
      field('checks').innerHTML = checks(row);
      if (row.losses_w) {
        const lossSum = Object.values(row.losses_w).reduce((sum, loss) => sum + loss, 0);
        field('efficiency').textContent = `已估損耗 ${fmt.format(lossSum * 1000)} mW，模型效率 ${fmt.format(row.efficiency * 100)}%。`;
        field('losses').innerHTML = `<dl class="power-losses">${Object.entries(row.losses_w).map(([key, loss]) =>
          `<div><dt>${lossNames[key]}</dt><dd><span>${fmt.format(loss * 1000)} mW</span><meter value="${loss}" max="${lossSum}" aria-label="${lossNames[key]}佔已估總損耗"></meter></dd></div>`).join('')}</dl>`;
      } else {
        field('efficiency').textContent = '目前工況超出以正向 CCM 估損耗的範圍。';
        field('losses').innerHTML = '';
      }
    }
    for (const id of ['vin','current','l','c']) field(id).addEventListener('change', update);
    update();
  };
  window.renderCourseOverview.courseSlug = 'power-electronics';
})();
