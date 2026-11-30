# Debye長度與屏蔽

電荷擾動在多遠範圍被載子重新分布屏蔽，是判斷準中性的重要尺度。

## 小擾動線性化

在非簡併平衡、均勻體區附近，以小電位擾動線性化Poisson可得：

$$
L_D=\sqrt{\frac{\epsilon k_BT}{q^2(n_0+p_0)}}.
$$

$n_0,p_0$是體區平衡濃度。單一多數載子主導時可忽略少數。此長度描述小訊號屏蔽，不是任意大偏壓下空乏寬度的同義詞。

## 算例與網格選擇

取300K、$\epsilon_{Si}=11.7\epsilon_0$、$n_0=10^{22}\,\mathrm{m^{-3}}$，少數可忽略，得到$L_D\approx40.9\,\mathrm{nm}$。提高多數濃度一百倍，Debye長度約縮成十分之一，但高濃度時仍需檢查非簡併假設。

若數值網格每格$1\,\mathrm{\mu m}$卻要解析數十奈米電荷變化，即使求解器回報收斂，也可能完全沒解析到空間結構。網格應相對重要物理長度做細化比較；並不是只要節點數看起來很多就足夠。

大反偏接面空乏區由總電荷和電壓共同決定，長度可遠大於體區Debye尺度。接觸放得夠遠、體區能恢復準中性、離散網格足夠細，是三個不同條件，專題會分開檢查。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大平衡PN能帶與費米能階"><img src="assets/figures/20.svg" alt="p側在左n側在右，電子能帶向右下降，平衡EF水平。" loading="lazy"></a><figcaption>能帶差是內部靜電能障；整個外部迴路仍滿足熱平衡。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「Debye長度與屏蔽」：沿圖讀出電位增加、電場向左；解釋水平EF與彎曲能帶可以同時成立。接著回答：多數濃度變為四倍，在同溫與相同模型下Debye長度怎麼變？</p></div>

**練習：**多數濃度變為四倍，在同溫與相同模型下Debye長度怎麼變？

<details><summary>展開解析</summary>

縮為二分之一，因為長度與濃度平方根成反比；這不等於所有接面空乏寬度都直接依同一倍率變化。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
