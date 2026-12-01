# 來源、版本與下一步：保留經典年份與實測範圍

經典數學沒有虛構年度新版；軟體環境則記錄當日穩定版。

## 一手來源與原創教材
主要觀念核對MIT OpenCourseWare的6.003 Signals and Systems，Fall 2011，Dennis Freeman講義，及Alan Oppenheim的RES.6-007公開課。後者公開頁標Spring 2011，原課程開發於1987年；不能改稱2026新版。另參照Steven W. Smith作者公開的The Scientist and Engineer’s Guide to Digital Signal Processing，用於有限記錄、DFT與濾波的工程脈絡。
本課文字、算例、72張SVG、24個互動實驗與標準函式庫程式均為本網站原創整理，並非上述課程翻譯或圖片重製。外部資料有各自版權；可公開閱讀不代表可把整本內容重新打包。完整來源連結與查核日期見教材資源中的`study/sources.md`。
## 軟體與驗證紀錄
查核日為2026-12-01，當日Python正式穩定版為3.15.2。獨立範例以該版實際執行，無第三方套件依賴；WAV使用未壓縮PCM16。程式包含66個測試與16個CLI模型入口，另有SignalBench產出CSV、兩份音檔、摘要與雜湊清單。網頁公式使用專案本地KaTeX靜態排版，無需讀者自己安裝數學套件。
驗證可分成解析恆等式、獨立演算法比對、有限網格收斂、DOM互動檢查與真實瀏覽器版面；各自報告，不互相代替。合成資料不代表真實電子儀器、聲卡或通訊鏈路已實測。每個轉換仍須附ROC、比例與支撐，例如
$$
\text{完整轉換描述}=\text{代數式}+\text{收斂條件}+\text{時間支撐與約定}.
$$
後續可接電路學與類比電路理解物理實現，接數位訊號處理深入濾波設計、多率與估測，再接控制系統、通訊原理或影像處理。這些是建議學習方向，不暗示所有延伸主題都已在本課完整實作；先完成學習單與整合專題，再按需求選下一條路。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/72.svg" target="_blank" rel="noopener" aria-label="放大數值CT卷積以解析解和步長收斂核對"><img src="assets/figures/72.svg" alt="梯形積分面板數增加時，對固定時間範圍解析卷積的最大誤差下降。" loading="lazy"></a><figcaption>在零到五秒的51點比較，非所有連續時間的嚴格一致誤差上界。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「來源、版本與下一步：保留經典年份與實測範圍」：比較面板加倍的誤差比，說明這是該案例的數值結果。再用本節條件回答：引用MIT公開課時，應寫2026最新版嗎？</p></div>

**練習：**引用MIT公開課時，應寫2026最新版嗎？

<details><summary>展開解析</summary>

不應；保留原始課程年份，另寫本課查核日。軟體基準與經典資料年份分開記錄。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
