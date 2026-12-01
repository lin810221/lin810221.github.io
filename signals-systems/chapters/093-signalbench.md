# SignalBench：可重算的雙音、低通與聲音

從原始數值到完整輸出，所有資料都明確標示為合成。

## 固定輸入與濾波器
取樣率8192Hz，產生4096點
$$
x[n]=0.55\sin(2\pi440n/8192)+0.25\sin(2\pi2800n/8192).
$$
使用65點、1000Hz截止的Hamming窗低通，完整卷積為4160點。CSV保留所有輸出樣本，輸入超出原支撐後補零；音檔也保留輸出尾端。群延遲為32樣本，沒有偷偷做零相位對齊。
## 執行與聆聽
完整解壓程式包，在`examples`執行：
```bash
python -m unittest discover -s . -p test_examples.py -v
python signalbench.py --output reports/my-signalbench
```
輸出資料夾必須不存在，以避免無意覆寫既有分析。程式只用標準函式庫，不連網、不讀麥克風。兩個音檔用同一個PCM縮放增益，不各自正規化，才能保留幅度比較；每個樣本四捨五入為16位整數，且檢查未剪裁。
<p>原始合成雙音：</p><audio controls preload="none" src="assets/audio/input.wav">可由頁首教材資源下載原始音檔。</audio>
<p>完整因果FIR輸出：</p><audio controls preload="none" src="assets/audio/filtered.wav">可由頁首教材資源下載濾波音檔。</audio>
聲音只作概念輔助，播放裝置、環境與聽覺會改變感受；精確增益仍以浮點資料和頻率響應為準。網頁可直接播放本地資源，程式ZIP含同版本音檔；純文字學習包保留圖與題目，不假裝附帶播放器環境。
執行結束另有摘要和SHA-256清單。先確認輸入參數和檔案完整，再解讀結果；雜湊證明資料一致，不證明物理模型本身正確。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/70.svg" target="_blank" rel="noopener" aria-label="放大SignalBench保留FIR起始與尾端的完整輸出"><img src="assets/figures/70.svg" alt="合成雙音輸入與因果FIR完整輸出疊加，記錄尾端沒有被靜默裁掉。" loading="lazy"></a><figcaption>由4096點輸入與65點FIR實算4160點完整輸出；圖僅放大起始區域。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「SignalBench：可重算的雙音、低通與聲音」：指出32樣本延遲及尾端資料，不能先對齊後宣稱原始無延遲。再用本節條件回答：輸出為什麼比輸入多64點，能直接裁成同長嗎？</p></div>

**練習：**輸出為什麼比輸入多64點，能直接裁成同長嗎？

<details><summary>展開解析</summary>

完整卷積長度為$4096+65-1=4160$；裁切是另一個輸出契約，會丟掉尾端，必須另說明。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py fir`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://docs.python.org/3.15/library/wave.html)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
