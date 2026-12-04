# 從乾淨下載包重跑與核對雜湊

驗證教材應包含程式、環境與原始結果。

## 先理解這個問題

選讀程式採查核日最新穩定Python3.15.2，只用標準函式庫。先解壓到新的資料夾、跑測試與20個計算入口，再將案例輸出到新的空目錄。不要覆寫原始驗證證據，這樣才可比較版本與找出差異。核心課文、圖解與互動閱讀不需要安裝Python。

## 定義、單位與條件

$$
h_f=\operatorname{SHA256}(\mathrm{bytes}(f))
$$

$h_f$ 是檔案位元組的雜湊識別。五份程式來源雜湊先將換行統一為LF；10份CSV與摘要採實際原始位元組雜湊，共11項，再記錄於清單。雜湊不是金融模型正確性的證明。

## 手算與情境判讀

在 `examples` 執行 `python -m unittest discover -s . -p test_derivatives.py -q`，再執行 `python hedgebench.py --output reports/new-run`。預期24結果、288帳目及10CSV，對照 `verification/manifest.json`；同版環境應原樣重現。

## 使用邊界與檢查

驗證紀錄區分實際3.15.2執行、原稿與DOM檢查、以及真實瀏覽器版面。重跑不需要金鑰、網路、私人交易資料或券商帳號；不同Python亂數或數學函式版本仍需重新記錄。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/51.svg" target="_blank" rel="noopener"><img src="assets/figures/51.svg" alt="同路徑三政策的結果不會一致；跳躍路徑、費率0.25%，24案例僅支持條件比較，不估勝率。" loading="lazy"></a><figcaption>跳躍路徑、費率0.25%，24案例僅支持條件比較，不估勝率。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「同路徑三政策的結果不會一致」：同時查看費用與最大借款，而非只排終值。 再回答本單元問題：輸出雜湊相同，能證明沒有金融模型風險嗎？</p></div>

**練習：**輸出雜湊相同，能證明沒有金融模型風險嗎？

<details><summary>展開解析</summary>

不能。它證明同位元組或可重現結果；公式、條件、資料適用性及執行限制仍須獨立驗證。

</details>

## 來源與適用範圍

[Python：3.15.2 Release](https://www.python.org/downloads/release/python-3152/)。2026-12-04交叉查核官方下載頁最新穩定版3.15.2；3.16預覽版未採用，選讀實作只用標準函式庫。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
