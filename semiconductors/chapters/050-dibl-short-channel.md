# 短通道效應、DIBL與穿通

當源汲距離縮短，閘極不再獨自控制源端障壁。

## 區分三個概念

短通道門檻滾降描述通道長度改變時門檻變化；DIBL描述汲極電壓改變造成源端障壁降低；穿通則是源汲耗盡與障壁控制嚴重耦合的導通問題。它們相關但並非同義。

$$
\mathrm{DIBL}\approx-\frac{V_T(V_{D2})-V_T(V_{D1})}{V_{D2}-V_{D1}}.
$$

門檻必須用相同抽取方法、相同溫度與對應電流條件。若汲電壓由0.05V增到0.8V、門檻由0.40V降至0.34V，DIBL約$0.08\,\mathrm{V/V}$，也可寫$80\,\mathrm{mV/V}$。

## 幾何控制與材料限制

薄體、多閘與環繞閘能改善靜電控制，但縮小氧化層、體厚與通道長也帶來穿隧、量子侷限、接觸、散射和變異。只把通道長減半再用同一平方律乘二，可能完全漏掉主導機制。

可用特徵靜電長度作趨勢判斷，但不同幾何的係數和邊界不同；本課不提供一個假裝通吃平面、Fin與GAA的精確長度式。圖中先追蹤汲極如何耦合源端，再到現代結構章比較控制面。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/38.svg" target="_blank" rel="noopener" aria-label="放大短通道：汲極也能降低源端障壁"><img src="assets/figures/38.svg" alt="閘極與汲極一起控制通道，短通道使汲極電壓更易改變源端能障並使門檻位移。" loading="lazy"></a><figcaption>概念能量剖面；不是任意短通道都能用同一DIBL係數。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「短通道效應、DIBL與穿通」：把DIBL與提高閘壓造成的變化分開，列出比較時固定的條件。接著回答：只在不同汲壓使用不同門檻抽取方法，算出的差能叫DIBL嗎？</p></div>

**練習：**只在不同汲壓使用不同門檻抽取方法，算出的差能叫DIBL嗎？

<details><summary>展開解析</summary>

不能可靠比較。抽取方法差本身就可能造成位移，必須固定方法與其他條件後再估汲極誘發效應。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
