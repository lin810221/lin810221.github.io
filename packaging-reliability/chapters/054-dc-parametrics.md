# DC參數、Force／Sense與量測條件

電壓、電流、漏電與電阻必須附激勵、極性和等待條件。

## 儀器量到的是整條路徑

Force端提供激勵，sense端觀察指定位置的電壓。兩線電阻可能包含引線與接觸壓降；四線Kelvin分離供流和感測，有助減少某些串聯影響，但仍受接點、漏電、儀器共模和輸入限制。極低電流量測還可能需要適當守衛、屏蔽、等待與污染控制。

在均勻電阻且線性、溫度固定的簡化情況：

$$
R_{2w}\approx R_{DUT}+R_{lead}+R_{contact}.
$$

假設DUT為0.1歐姆、兩端合計附加0.02歐姆，兩線讀值約0.12歐姆，偏高20%。改成Kelvin後仍應檢查感測位置與接觸，不應直接保證量測完全無偏差。

## 限值和原始量測分開保存

漏電需附端點、供電、未用腳狀態、溫度與等待時間；參考電壓或增益則需附負載與工作模式。同樣數值在不同條件下可能代表不同結果。儀器compliance是保護和量測狀態的一部分，達到compliance不能當作正常數值默默通過。

練習比較兩份電阻報告，先核對供流、感測與溫度，再看差值是否可由路徑解釋。不要只因測量位數較多，就認為接觸和系統偏差已經更小。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/41.svg" target="_blank" rel="noopener" aria-label="放大Force／sense與量測極性需明確"><img src="assets/figures/41.svg" alt="兩線量測把引線壓降包含在內，四線概念分開供流與感測。" loading="lazy"></a><figcaption>未畫完整回流與儀器保護；真實量測需考慮極性、compliance及安全範圍。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「DC參數、Force／Sense與量測條件」：標出電流與電壓量測端，指出Kelvin何時仍受接觸問題限制。再用本節條件回答：Kelvin四線量測能否消除所有接觸、漏電與儀器誤差？</p></div>

**練習：**Kelvin四線量測能否消除所有接觸、漏電與儀器誤差？

<details><summary>展開解析</summary>

不能。它減少某些供流路徑壓降的影響，仍需正確感測位置、接觸、儀器範圍與校準。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.teradyne.com/test-cell-solutions/)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
