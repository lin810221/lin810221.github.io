# FxBench：讀結果與乾淨重跑

同一頁保留已執行逐月帳，不把它冒充即時模擬。

## 先理解這個問題

首頁的案例面板讀取實際Python執行後隨課發布的資料；切換條件是在已執行案例中查找，並非在瀏覽器啟動Python。單純公式面板則由本機JavaScript計算，另用獨立Python向量核對。兩種功能清楚區分，讀者可依需求下載重算。

## 定義、單位與條件

下載包有十份CSV、結果摘要與十一個原始結果檔的SHA-256清單，另記五份程式來源的LF正規化雜湊。CSV固定CRLF、JSON固定LF，避免作業系統換行造成假差異；實測基準為Python 3.15.2、七十項測試與二十入口。

## 手算與情境判讀

解壓後先閱讀 `README.md`，執行 `python -m unittest -v test_fx.py`，再執行 `python run_examples.py all`，最後以 `python fxbench.py --output reports/reproduction` 產生新的結果。對照資料字典、逐月現金與未付，不能只看單一最高期末值。

## 使用邊界與檢查

固定策略的比較包含保費、價差及案例資金成本，卻沒有真實機率；因此不排名推薦商品。若改策略、程式或輸入，應另存新結果與來源雜湊，不覆蓋原本凍結證據。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/51.svg" target="_blank" rel="noopener"><img src="assets/figures/51.svg" alt="下載、測試、重跑、核對來源與結果；雜湊支持追溯與完整性，不保證模型假設或真實交易合規。" loading="lazy"></a><figcaption>雜湊支持追溯與完整性，不保證模型假設或真實交易合規。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「下載、測試、重跑、核對來源與結果」：說明雜湊在證明哪一層一致性。 再回答本單元問題：改完程式後沿用舊摘要，會造成什麼問題？</p></div>

**練習：**改完程式後沿用舊摘要，會造成什麼問題？

<details><summary>展開解析</summary>

摘要中的來源雜湊與實際程式不一致，結果無法追溯。要重新測試、產生新證據並保留版本。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py funding`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Python：3.15.2 Release](https://www.python.org/downloads/release/python-3152/)。2026-12-04核對官方最新穩定3.15.2並實測；選讀僅用標準函式庫，核心課程不需程式。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
