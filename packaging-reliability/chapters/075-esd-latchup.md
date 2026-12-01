# ESD的HBM／CDM與Latch-up

短時間電性應力有特定模型，與長期壽命或板級防護不能混用。

## 相同縮寫要回到定義

ESD的HBM是Human Body Model，以特定放電網路描述一類元件級情境；CDM是Charged Device Model，關注帶電裝置放電的另一類快速情境。這裡的HBM不是高帶寬記憶體。兩種模型在波形、電流路徑和裝置條件不同，額定值不能直接互相換算。

元件級ESD和系統級ESD試驗也有不同電流路徑、接地與外部保護，不能以元件某個額定值保證整個產品在使用中可承受任意放電。封裝端點、寄生和接觸會影響實際應力，需要適用方法及合格設備。

## Latch-up是另一種機制

Latch-up涉及寄生結構觸發並維持不正常低阻導通，需依裝置、注入與供電條件測試。ESD耐受和latch-up抗性並不是同一項性能，即使兩者都可能造成大電流或損壞。測試和防護應各自定義判據與工作範圍。

本課以機制和試驗分工教學，不提供可自行施加到實體晶片的放電或注入步驟。讀規格時先核對試驗模型、版本、端點、波形和失效判定；一個電壓數字離開這些條件，工程意義就很有限。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener" aria-label="放大HBM、CDM與Latch-up是不同模型和機制"><img src="assets/figures/57.svg" alt="左側由外部放電網路流入DUT代表HBM，右側帶電DUT向地放電代表CDM，下方分列寄生導通的latch-up。" loading="lazy"></a><figcaption>示意電荷與路徑；未提供放電配方，元件級、系統級和記憶體HBM皆需區分。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「ESD的HBM／CDM與Latch-up」：先找電荷放在哪裡，再分辨放電和維持性寄生導通；不要與HBM記憶體混淆。再用本節條件回答：元件通過HBM ESD測試，能否同時代表CDM、系統級ESD和latch-up都通過？</p></div>

**練習：**元件通過HBM ESD測試，能否同時代表CDM、系統級ESD和latch-up都通過？

<details><summary>展開解析</summary>

不能。模型、波形、路徑與機制不同，各需適用方法和證據。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.ti.com/en-us/quality-reliability/faqs)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
