# 把DFT接回物理時間：取樣間隔與索引原點

數學座標正確之後，還要恢復量綱與時間位置。

## 連續轉換的有限近似
若樣本$x[n]=x(t_0+n\Delta t)$、$0\le n<N$，以矩形求積近似連續轉換，得到
$$
X_{\rm CT}(\omega_k)\approx\Delta t\,e^{-j\omega_kt_0}X_{\rm DFT}[k],\qquad
\omega_k=\frac{2\pi k}{N\Delta t}.
$$
相位因子來自記錄起點，$\Delta t$來自積分面積。直接把DFT模長當成CTFT，會漏掉時間單位。這個近似只涵蓋有限記錄與有限求積精度；若窗外能量未忽略，或頻率高到混疊，增加數字小數位也不會改善模型缺失。
## 報告與算例
例如取樣率1000Hz、長度1000、起點0秒，頻率格距1Hz；CTFT近似需乘0.001秒。若起點改為2秒，還要乘$e^{-j2\omega}$。實數單邊音調振幅則是另一種歸一化，通常除以有效樣本或窗總和，不能再把它當CTFT單位。
能量近似同樣需要
$$
E_{\rm CT}\approx\Delta t\sum_n|x[n]|^2.
$$
本課的CSV把索引、秒與取樣率分開保存，音檔則把取樣率寫入標頭。若只傳一串數值而丟掉這些資訊，別人就無法判斷頻率、時間延遲或積分能量。讀取不同來源資料時先檢查取樣是否等間距、時間戳是否連續、單位是否一致，再決定能否直接使用FFT，而不是先畫頻譜再猜座標。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/67.svg" target="_blank" rel="noopener" aria-label="放大同一樣本頻率在不同取樣率代表不同赫茲"><img src="assets/figures/67.svg" alt="固定離散角頻率，改取樣率會改變實際連續頻率。" loading="lazy"></a><figcaption>沒有取樣率的數列可做DT分析，但無法唯一標成實際秒和Hz。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「把DFT接回物理時間：取樣間隔與索引原點」：使用取樣率換算，避免把每樣本角頻率當每秒角頻率。再用本節條件回答：取樣間隔減半而記錄物理訊號範圍不變，CT能量近似還能只比較平方和嗎？</p></div>

**練習：**取樣間隔減半而記錄物理訊號範圍不變，CT能量近似還能只比較平方和嗎？

<details><summary>展開解析</summary>

不能；應比較$\Delta t\sum|x[n]|^2$，平方和本身會隨樣本密度改變。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec17/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
