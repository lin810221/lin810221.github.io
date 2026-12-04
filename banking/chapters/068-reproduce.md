# 乾淨下載包、原始輸出與版本

重現計算和證明真實世界是兩件事。

## 先理解這個問題

選讀實作採2026-12-04核對的最新穩定Python3.15.2，只用標準函式庫。先解壓新資料夾、執行測試與20入口，再把BankBench輸出到空目錄。保留原始驗證資料，才能比較自己的執行與教材，核心閱讀不需安裝Python。

## 定義、單位與條件

$$
h_f=\operatorname{SHA256}(\mathrm{bytes}(f))
$$

五份來源雜湊採LF正規化，10CSV與摘要共11份輸出採實際原始位元組雜湊；清單不包含自己。雜湊能檢查內容或重現一致，不驗證模型的經濟適用性。

## 手算與情境判讀

在 `examples` 執行 `python -m unittest discover -s . -p test_banking.py -q`，再執行 `python bankbench.py --output reports/new-run`。預期71項測試、12基準事件、24壓力案及61筆壓力事件，輸出10CSV並對照驗證清單。

## 使用邊界與檢查

實際執行環境、DOM閱讀器、圖解預覽與真實瀏覽器版面分別驗收。程式不連銀行或券商，不需金鑰和私人帳戶；其他Python或數學環境若結果不同，應保留版本再比較。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/51.svg" target="_blank" rel="noopener"><img src="assets/figures/51.svg" alt="同樣50%提款，四政策各有條件；同一起點、同0.8售價與10%擔保折減；政策不是實際央行規則。" loading="lazy"></a><figcaption>同一起點、同0.8售價與10%擔保折減；政策不是實際央行規則。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「同樣50%提款，四政策各有條件」：同時比較未付、借款和出售損失。 再回答本單元問題：輸出雜湊一致，是否表示可拿來判定真實銀行安全？</p></div>

**練習：**輸出雜湊一致，是否表示可拿來判定真實銀行安全？

<details><summary>展開解析</summary>

不能。它支持內容與可重現性；資料、假設、正式監理及法律適用還要另外驗證。

</details>

## 來源與適用範圍

[Python：3.15.2 Release](https://www.python.org/downloads/release/python-3152/)。2026-12-04核對官方最新穩定3.15.2並實際執行；選讀只用標準函式庫，主課不需程式。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
