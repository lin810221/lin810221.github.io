(() => {
  'use strict';
  const demo = window.PT100_DEMO;
  const fmt = new Intl.NumberFormat('zh-TW', {maximumFractionDigits: 3});
  const format = value => fmt.format(value);

  function waveFigure(row) {
    const x = t => 60 + 487 * t;
    const y = value => 105 - 71 * value;
    const polyline = (column, color, dash = '') => {
      const points = row.curves.map(point => `${x(point[0]).toFixed(2)},${y(point[column]).toFixed(2)}`).join(' ');
      return `<polyline points="${points}" fill="none" stroke="${color}" stroke-width="2.6" ${dash}/>`;
    };
    return `<svg class="daq-wave" viewBox="0 0 590 230" role="img" aria-label="原正弦波、第一奈奎斯特頻帶中的等價正弦波，以及兩者共有的樣本">
      <path d="M60 25V185H547 M60 105H547" fill="none" stroke="#56748c"/>
      ${polyline(1, '#8ee0ce')}${polyline(2, '#beb6fd', 'stroke-dasharray="4 5"')}
      ${row.samples.map(([t, value]) => `<circle cx="${x(t).toFixed(2)}" cy="${y(value).toFixed(2)}" r="4" fill="#f6c487"/>`).join('')}
      <g fill="#c8deed" font-size="14" font-family="system-ui,sans-serif">
        <text x="19" y="39">+1</text><text x="36" y="110">0</text><text x="19" y="180">−1</text>
        <text x="56" y="208">0</text><text x="290" y="208">0.5</text><text x="529" y="208">1 s</text>
      </g>
    </svg>`;
  }

  function validationRows() {
    return demo.validation.map(row => `<tr><th scope="row">${format(row.reference_c)}</th><td>${format(row.error_before_c)}</td><td>${format(row.error_after_c)}</td></tr>`).join('');
  }

  const statusMessages = {
    'within-interval': '參考值落在示範報告區間內。',
    'reference-check': '獨立參考點超出示範區間。這組資料模擬校準後漂移。',
    'quality-check': '擷取品質需複驗。摘要只使用有效樣本。',
  };

  window.renderCourseOverview = ({course, saved, main, toc, footer, escapeHTML}) => {
    const lesson = course.lessons.find(item => item.id === saved.last) || course.lessons[0];
    const roadmap = course.groups.map(group => {
      const first = course.lessons.find(item => item.group === group.id);
      return `<li><a href="#${first.id}"><span class="mono">${group.number}</span><span><strong>${escapeHTML(group.title)}</strong><small>${escapeHTML(group.description)}</small></span><span aria-hidden="true">↗</span></a></li>`;
    }).join('');

    main.innerHTML = `
<section class="course-hero daq-hero" id="intro"><div>
  <div class="eyebrow">ELECTRONIC MEASUREMENT <span>／ DAQ</span></div>
  <h1>電子量測、<br>感測器與資料擷取<span class="hero-period">.</span></h1>
  <p class="hero-description">沿著一筆讀值追到感測器、類比電路、採樣時刻和校準資料，再決定可以報到什麼精度。</p>
  <div class="hero-meta"><span><b>${course.groups.length}</b> 章</span><span><b>${course.lessons.length}</b> 個單元</span><span><b>${course.visuals.length}</b> 張圖解</span><span><b>3</b> 個互動面板</span></div>
  <div class="hero-actions"><a class="primary-button" href="#${lesson.id}">${lesson.id === saved.last ? '繼續學習' : '從第一單元開始'} ↗</a><a class="text-link" href="#overview/labs">操作量測實驗 ↓</a></div>
</div><img class="daq-hero-art" src="../assets/course-icons/measurement-daq.svg" alt="感測訊號經過電路前端後形成等間距取樣點"></section>
<section id="roadmap" class="daq-section"><h2>課程章節</h2><ol class="daq-roadmap">${roadmap}</ol></section>
<section id="labs" class="daq-section" aria-labelledby="labs-title">
  <h2 id="labs-title">量測鏈實驗</h2>
  <section class="daq-panel" aria-labelledby="daq-alias-heading">
    <h3 id="daq-alias-heading">取樣與混疊</h3><p>試著以 10 Hz 擷取 13 Hz，再改為 20 Hz。圓點是兩條曲線共有的樣本。</p>
    <div class="daq-controls" role="group" aria-label="混疊工況">
      <label>輸入頻率<select id="daq-signal"><option value="3">3 Hz</option><option value="7">7 Hz</option><option value="13" selected>13 Hz</option></select></label>
      <label>取樣率<select id="daq-rate"><option value="10" selected>10 Hz</option><option value="20">20 Hz</option></select></label>
    </div>
    <p id="daq-alias-status" class="daq-status" role="status"></p>
    <div id="daq-wave"></div>
    <p class="daq-legend"><span>實線　原訊號</span><span>虛線　等價頻率</span><span>圓點　取樣值</span></p>
  </section>
  <div class="daq-panels">
    <section class="daq-panel" aria-labelledby="daq-validation-heading">
      <h3 id="daq-validation-heading">校準與留出點</h3><p>用 0 與 50 °C 建立碼到電阻的關係，再對未參與校準的溫度驗證。數字為合成讀值誤差。</p>
      <div class="daq-table"><table><caption class="sr-only">獨立參考點校準誤差</caption><thead><tr><th scope="col">參考（°C）</th><th scope="col">校準前（°C）</th><th scope="col">校準後（°C）</th></tr></thead><tbody id="daq-validation">${validationRows()}</tbody></table></div>
    </section>
    <section class="daq-panel" aria-labelledby="daq-report-heading">
      <h3 id="daq-report-heading">資料品質與量測報告</h3><p>三個情境的參考皆為 25 °C。區間採示範用的不確定度分量與涵蓋因子 2。</p>
      <label>重播情境<select id="daq-case"><option value="nominal" selected>基準</option><option value="drift">校準後漂移</option><option value="gaps">缺筆與超量程</option></select></label>
      <p id="daq-report-status" class="daq-status" role="status"></p>
      <div class="daq-table"><table><caption class="sr-only">擷取品質與量測摘要</caption><tbody id="daq-report"></tbody></table></div>
    </section>
  </div>
</section>
<section id="downloads" class="daq-section"><h2>下載與重跑</h2><p>程式可重建合成原始碼、校準與驗收報告。學習包提供原創圖解、接線核對與空白驗收欄位。</p>
  <div class="hero-actions"><a class="secondary-button" download href="examples.zip">下載離線範例 ↓</a><a class="secondary-button" download href="study-pack.zip">下載圖解與驗收表 ↓</a><a class="text-link" href="examples/README.md">執行說明 ↗</a></div>
</section>${footer}`;
    toc.innerHTML = '<h2 class="toc-label">本頁導覽</h2><div class="toc-links"><a href="#overview/intro">課程簡介</a><a href="#overview/roadmap">課程章節</a><a href="#overview/labs">量測鏈實驗</a><a href="#overview/downloads">下載與重跑</a></div>';

    const field = name => main.querySelector('#daq-' + name);
    function updateAlias() {
      const signal = Number(field('signal').value || 13);
      const rate = Number(field('rate').value || 10);
      const row = demo.aliases.find(item => item.signal_hz === signal && item.sample_hz === rate);
      field('alias-status').textContent = row.alias_hz === signal
        ? `${signal} Hz 在第一奈奎斯特頻帶內。`
        : `${signal} Hz 以 ${rate} Hz 取樣，與 ${row.alias_hz} Hz 的對應相位正弦波共用取樣值。`;
      field('wave').innerHTML = waveFigure(row);
    }

    function updateReport() {
      const row = demo.reports[field('case').value || 'nominal'];
      field('report-status').textContent = statusMessages[row.status];
      const items = [
        ['有效 / 預排', `${row.valid} / ${row.expected}`],
        ['缺筆序號', row.missing.join('、') || '無'],
        ['超量程序號', row.overrange.join('、') || '無'],
        ['有效樣本平均', `${format(row.mean_c)} °C`],
        ['相對參考的差', `${format(row.error_c)} °C`],
        ['示範擴展不確定度', `${format(row.expanded_u_c)} °C`],
      ];
      field('report').innerHTML = items.map(([label, value]) =>
        `<tr><th scope="row">${label}</th><td>${value}</td></tr>`).join('');
    }
    for (const id of ['signal','rate']) field(id).addEventListener('change', updateAlias);
    field('case').addEventListener('change', updateReport);
    updateAlias();
    updateReport();
  };
  window.renderCourseOverview.courseSlug = 'measurement-daq';
})();
