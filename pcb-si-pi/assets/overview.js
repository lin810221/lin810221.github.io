(() => {
  'use strict';
  const demo = window.PCB_DEMO;
  const format = new Intl.NumberFormat('zh-TW', {maximumFractionDigits: 3}).format;
  const mint = '#92dfc8';
  const lilac = '#b9b8fa';
  const amber = '#f0bc85';
  const configurations = {bulk: '大容量電容', local: '加本地去耦', damped: '再加示範阻尼'};

  function axes({x, y, xticks, yticks, xlabel, ylabel}) {
    const grid = yticks.map(([value, label]) =>
      `<path d="M70 ${y(value)}H574" stroke="#314459"/><text x="62" y="${y(value) + 5}" text-anchor="end">${label}</text>`
    );
    const ticks = xticks.map(([value, label]) =>
      `<path d="M${x(value)} 180v5" stroke="#819bb5"/><text x="${x(value)}" y="204" text-anchor="middle">${label}</text>`
    );
    return `<g fill="#c8deed" font-size="13" font-family="system-ui,sans-serif">
      ${grid.join('')}${ticks.join('')}
      <path d="M70 22V180H574" fill="none" stroke="#819bb5"/>
      <text x="70" y="16">${ylabel}</text><text x="322" y="229" text-anchor="middle">${xlabel}</text>
    </g>`;
  }

  function steps(points, x, y, end, color, dash = '') {
    const commands = ['M' + x(0) + ' ' + y(0)];
    for (const [time, value] of points) commands.push(`H${x(time).toFixed(2)}V${y(value).toFixed(2)}`);
    commands.push(`H${x(end)}`);
    return `<path d="${commands.join(' ')}" fill="none" stroke="${color}" stroke-width="2.6" ${dash}/>`;
  }

  function stepChart(row) {
    const end = Math.max(row.source.at(-1)[0], row.load.at(-1)[0]) + row.delay_ns;
    const x = value => 70 + 504 * value / end;
    const y = value => 180 - 80 * value;
    return `<svg class="pcb-wave" viewBox="0 0 620 240" role="img" aria-label="發送端與接收端在每次反射抵達時的電壓階梯">
      ${axes({x, y, xticks: [0, end / 2, end].map(value => [value, format(value)]),
        yticks: [[0, '0'], [0.5, '0.5'], [1, '1'], [1.5, '1.5']], xlabel: '時間（ns）', ylabel: '電壓（V）'})}
      ${steps(row.load, x, y, end, mint)}
      ${steps(row.source, x, y, end, lilac, 'stroke-dasharray="5 4"')}
    </svg>`;
  }

  function pdnChart(id) {
    const row = demo.pdn[id];
    const x = value => 70 + 126 * Math.log10(value / 1e4);
    const y = value => 180 - 158 * Math.log10(value / 0.01) / Math.log10(200);
    const curves = Object.entries(demo.pdn).map(([key, sample]) => {
      const points = sample.points.map(([hz, z]) => `${x(hz).toFixed(2)},${y(z).toFixed(2)}`).join(' ');
      const selected = key === id;
      return `<polyline points="${points}" fill="none" stroke="${selected ? mint : '#526983'}" stroke-width="${selected ? 2.6 : 1.1}"/>`;
    });
    const [low, high] = row.band_hz;
    const tick = y(row.target_ohm);
    return `<svg class="pcb-wave" viewBox="0 0 620 240" role="img" aria-label="三種去耦配置的阻抗掃描，強調目前選取配置和示範目標">
      <rect x="${x(low)}" y="22" width="${x(high) - x(low)}" height="158" fill="#1b3447"/>
      ${axes({x, y, xticks: [[1e4, '10 k'], [1e5, '100 k'], [1e6, '1 M'], [1e7, '10 M'], [1e8, '100 M']],
        yticks: [[0.01, '10'], [0.1, '100'], [1, '1,000']], xlabel: '頻率（Hz，對數）', ylabel: '阻抗大小（mΩ，對數）'})}
      ${curves.join('')}
      <path d="M${x(low)} ${tick}H${x(high)}" stroke="${amber}" stroke-width="2" stroke-dasharray="5 4"/>
      <circle cx="${x(row.peak_hz)}" cy="${y(row.peak_ohm)}" r="4.5" fill="${mint}" stroke="#0f2030" stroke-width="2"/>
    </svg>`;
  }

  window.renderCourseOverview = ({course, saved, main, toc, footer, escapeHTML}) => {
    const first = course.lessons.find(item => item.id === saved.last) || course.lessons[0];
    const roadmap = course.groups.map(group => {
      const start = course.lessons.find(item => item.group === group.id);
      return `<li><a href="#${start.id}"><span class="mono">${group.number}</span><span><strong>${escapeHTML(group.title)}</strong><small>${escapeHTML(group.description)}</small></span><span aria-hidden="true">↗</span></a></li>`;
    }).join('');

    main.innerHTML = `
<section id="intro" class="course-hero pcb-hero"><div>
  <div class="eyebrow">PCB DESIGN <span>／ SI &amp; PI</span></div>
  <h1>PCB、訊號完整性<br>與電源完整性<span class="hero-period">.</span></h1>
  <p class="hero-description">以一塊四層數位板練習疊構、回流和走線。沿著同一塊板追查反射、串擾與供電阻抗，最後把模型和量測寫進驗收表。</p>
  <div class="hero-meta"><span><b>${course.groups.length}</b> 章</span><span><b>${course.lessons.length}</b> 個單元</span><span><b>${course.visuals.length}</b> 張圖解</span><span><b>3</b> 個互動實驗</span></div>
  <div class="hero-actions"><a class="primary-button" href="#${first.id}">${first.id === saved.last ? '繼續學習' : '從疊構開始'} ↗</a><a class="text-link" href="#overview/labs">操作四層板實驗 ↓</a></div>
</div><img class="pcb-hero-art" src="../assets/course-icons/pcb-si-pi.svg" alt="四層電路板剖面與訊號走線、接地平面及本地去耦"></section>
<section id="roadmap" class="pcb-section"><h2>課程章節</h2><ol class="pcb-roadmap">${roadmap}</ol></section>
<section id="labs" class="pcb-section" aria-labelledby="labs-title">
  <h2 id="labs-title">四層板互動實驗</h2>
  <section class="pcb-panel pcb-lab" aria-labelledby="pcb-si-title">
    <h3 id="pcb-si-title">接收端何時出現反射</h3><p>對 50 Ω 無損線施加 1 V 理想步階。先將源阻由 10 Ω 改為 50 Ω，觀察接收端首次到達值和後續跳變，再改線長比較延遲。</p>
    <div class="pcb-controls" role="group" aria-label="傳輸線條件">
      <label>線長<select id="pcb-length"><option value="60">60 mm</option><option value="180" selected>180 mm</option></select></label>
      <label>等效源阻<select id="pcb-source"><option value="10" selected>10 Ω</option><option value="50">50 Ω</option></select></label>
      <label>負載<select id="pcb-load"><option value="open" selected>開路</option><option value="50">50 Ω</option></select></label>
    </div>
    <p id="pcb-si-status" class="pcb-status" role="status"></p><div id="pcb-si-chart"></div>
    <p class="pcb-legend"><span>實線　接收端</span><span class="pcb-source-key">虛線　發送端</span></p>
    <p>圖中只保留最初幾次往返。直流終值由端點條件另外計算。</p>
  </section>
  <section class="pcb-panel pcb-lab" aria-labelledby="pcb-pdn-title">
    <h3 id="pcb-pdn-title">去耦配置與反共振</h3><p>比較三種供電網路（PDN）。切換配置，找到 100 kHz 到 20 MHz 內的最高掃描值，並與 100 mΩ 示範目標比較。</p>
    <div class="pcb-controls"><label>電容配置<select id="pcb-cap"><option value="bulk">大容量電容</option><option value="local" selected>加本地去耦</option><option value="damped">再加示範阻尼</option></select></label></div>
    <p id="pcb-pdn-status" class="pcb-status" role="status"></p><div id="pcb-pdn-chart"></div>
    <p class="pcb-legend"><span>亮線　所選配置</span><span>虛線　示範目標</span></p>
    <p>陰影標出判定頻帶。圓點是所選配置在該頻帶最高的掃描點。</p>
  </section>
  <section class="pcb-panel pcb-lab" aria-labelledby="pcb-tdr-title">
    <h3 id="pcb-tdr-title">用 TDR 找阻抗變化</h3><p>從 50 Ω 參考阻抗出發。變更不連續點的位置或阻抗，比較第一次回波的極性和時間。</p>
    <div class="pcb-controls" role="group" aria-label="TDR 條件">
      <label>距參考平面<select id="pcb-distance"><option value="66" selected>66 mm</option><option value="132">132 mm</option></select></label>
      <label>不連續點阻抗<select id="pcb-impedance"><option value="30">30 Ω</option><option value="75" selected>75 Ω</option></select></label>
    </div>
    <p id="pcb-tdr-status" class="pcb-status" role="status"></p>
    <div class="pcb-table"><table><caption class="sr-only">以反射與飛行時間推回阻抗與位置</caption><tbody id="pcb-tdr-result"></tbody></table></div>
  </section>
</section>
<section id="downloads" class="pcb-section"><h2>下載與重跑</h2><p>Python 範例可離線重建三組資料。學習包包含原創圖解、專題工作表與核對答案。</p>
  <div class="hero-actions"><a class="secondary-button" download href="examples.zip">下載離線範例 ↓</a><a class="secondary-button" download href="study-pack.zip">下載圖解與驗收表 ↓</a><a class="text-link" href="examples/README.md">執行說明 ↗</a></div>
</section>${footer}`;
    toc.innerHTML = '<h2 class="toc-label">本頁導覽</h2><div class="toc-links"><a href="#overview/intro">課程簡介</a><a href="#overview/roadmap">課程章節</a><a href="#overview/labs">四層板實驗</a><a href="#overview/downloads">下載與重跑</a></div>';

    const field = name => main.querySelector('#pcb-' + name);
    function updateSI() {
      const length = Number(field('length').value || 180);
      const source = Number(field('source').value || 10);
      const load = field('load').value === '50' ? 50 : null;
      const row = demo.si.find(item => item.length_mm === length && item.source_ohm === source && item.load_ohm === load);
      field('si-status').textContent = `首次到達 ${format(row.delay_ns)} ns，接收端升至 ${format(row.first_load_v)} V。直流終值 ${format(row.dc_load_v)} V。`;
      field('si-chart').innerHTML = stepChart(row);
    }
    function updatePDN() {
      const id = field('cap').value || 'local';
      const row = demo.pdn[id];
      const verdict = row.meets_sampled_target ? '指定頻帶的掃描點符合目標' : '指定頻帶有掃描點超過目標';
      field('pdn-status').textContent = `${configurations[id]}在 ${format(row.peak_hz / 1e6)} MHz 掃到頻帶內最高值 ${format(row.peak_ohm * 1000)} mΩ。${verdict}。`;
      field('pdn-chart').innerHTML = pdnChart(id);
    }
    function updateTDR() {
      const distance = Number(field('distance').value || 66);
      const impedance = Number(field('impedance').value || 75);
      const row = demo.tdr.find(item => item.distance_mm === distance && item.impedance_ohm === impedance);
      field('tdr-status').textContent = `反射係數 ${format(row.rho)}，回波在 ${format(row.roundtrip_ns)} ns 抵達。`;
      field('tdr-result').innerHTML = `<tr><th scope="row">由往返時間估得距離</th><td>${format(row.estimated_distance_mm)} mm</td></tr>
        <tr><th scope="row">由反射係數估得阻抗</th><td>${format(row.estimated_ohm)} Ω</td></tr>`;
    }
    for (const id of ['length', 'source', 'load']) field(id).addEventListener('change', updateSI);
    for (const id of ['distance', 'impedance']) field(id).addEventListener('change', updateTDR);
    field('cap').addEventListener('change', updatePDN);
    updateSI();
    updatePDN();
    updateTDR();
  };
  window.renderCourseOverview.courseSlug = 'pcb-si-pi';
})();
