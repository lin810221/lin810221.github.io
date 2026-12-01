# ATE、Handler、Prober與介面硬體

測試結果來自整個cell，DUT以外的問題也能產生fail。

## 測試系統的分工

ATE提供激勵、供電、量測和判定；介面板、socket或probe card把儀器接到DUT；handler或prober負責定位、接觸和環境控制。測試程式協調向量、時序、限值與資料記錄。每一層都有版本、校準與維護需求，不是一份程式跑起來就代表整個cell已驗收。

接觸器磨耗可造成間歇開路，治具寄生可改變高速結果，溫控達成環境設定也不一定代表接面已穩定。若某site獨有fail，應比較通道、接觸與局部條件；若所有site一起漂移，還要查共用供電、程式和校準。

## 啟動一個測項前要定義

列出量測對象、激勵、穩定時間、儀器範圍、保護、取樣、限值與原始資料。對開短路檢查，必須避免超過端點和裝置可承受條件；本課不給通用電壓或電流配方，實機依產品與合格程序。選讀程式不會連接儀器。

報告分開寫測試程式已模擬、離線資料已分析、治具已驗證和實機已量測。這些狀態若混在一起，讀者容易把只在電腦上跑過的範例當成產線可用流程。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大ATE是一整個測試cell，不只是測試程式"><img src="assets/figures/40.svg" alt="主機、儀器、介面板、接觸器、DUT與handler／prober分工。" loading="lazy"></a><figcaption>本課以測試流程與離線資料教學，沒有連接實體測試機。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「ATE、Handler、Prober與介面硬體」：對同一fail提出DUT、接觸與儀器三種可區分假說。再用本節條件回答：同一程式只在某一site大量fail，是否應立即把所有DUT判成同一缺陷？</p></div>

**練習：**同一程式只在某一site大量fail，是否應立即把所有DUT判成同一缺陷？

<details><summary>展開解析</summary>

不應。先比較site通道、socket／probe、治具、供電和校準，再用可逆對照縮小原因。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.teradyne.com/test-cell-solutions/)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
