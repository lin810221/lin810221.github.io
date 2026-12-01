# 執行、共同窗口與下載包重現

完整解壓後，用同一入口重跑資料、模型與驗收。

## 從零執行

Python3.15.2標準函式庫，不需API、GPU或pip套件：

```sh
python test_examples.py
python run_models.py --list
python fabbench.py --output reports/first
```

Windows可用虛擬環境的完整python路徑或`py -3.15`；macOS與Linux可用`python3.15`。輸出目錄須尚不存在，避免覆蓋已記錄證據。

## 看產物而不只看成功訊息

design有18筆合成資料，holdouts有五點，window有1681個編碼網格，summary列模型與來源雜湊，manifest驗證四份產物原始位元組。共同教學規格是CD38至42nm、殘厚至少75nm。

記錄結果有987個網格點合格。邊界用$10^{-9}\,\mathrm{nm}$只處理浮點捨入，不是物理製程裕量；不確定量與真正設備分布並未建模。網頁最後實驗重播記錄，不會偷偷在瀏覽器執行Python。

修改資料或模型後需重新產報告。來源雜湊先統一文字換行，產物CSV和JSON則固定LF，讓跨平台追溯更清楚；不可拿舊報告替新程式背書。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/59.svg" target="_blank" rel="noopener" aria-label="放大實算合成窗口：亮色為共同可行點"><img src="assets/figures/59.svg" alt="以已執行QR模型在1681個網格點計算CD與光阻殘厚，亮色為共同規格內。" loading="lazy"></a><figcaption>合成規格：線寬38至42nm、殘厚至少75nm；987個網格點合格，不是量產良率。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「執行、共同窗口與下載包重現」：在相同CD下比較殘厚，說明為何不能只沿單一最佳曲線選點。再檢查：987除以1681，可以直接當成這項製程的良率嗎？</p></div>

**練習：**987除以1681，可以直接當成這項製程的良率嗎？

<details><summary>展開解析</summary>

不能。那是等權設計網格的可行比例，不是實際輸入分布、缺陷與產品測試下的觀測良率。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www.python.org/downloads/source/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
