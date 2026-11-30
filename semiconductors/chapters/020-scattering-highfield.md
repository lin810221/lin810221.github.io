# 散射、速度飽和與平均自由程

高場與短通道下，低場遷移率不再足以描述輸運。

## 為何提高場不會永遠線性增速

低場時平均速度約與電場成正比；高場會改變載子能量與散射。常見的教學插值為：

$$
v(E)=\frac{\mu E}{1+|\mu E|/v_{sat}}.
$$

$v_{sat}$是此模型的速度尺度。低場回到$\mu E$，高場趨向有限速度；這是趨勢模型，不是所有材料與晶向的通用精確公式。電子速度需另帶反電場方向。

## 長度尺度也會使近似失效

$$
\ell\sim v_{typ}\tau_m.
$$

$\ell$是散射相關長度的估計，$v_{typ}$是代表速度，$\tau_m$是相應散射時間。當通道與特徵散射長度相近，局部漂移擴散可能不足，需考慮準彈道、非局部與量子輸運。

以$\mu=0.135\,\mathrm{m^2/(V\,s)}$、$v_{sat}=10^5\,\mathrm{m/s}$作教學參數，$E=10^6\,\mathrm{V/m}$時線性式給$1.35\times10^5\,\mathrm{m/s}$，插值式僅約$5.74\times10^4\,\mathrm{m/s}$。這個差異說明外推危險，不代表後者已被真實矽量測校準。

MOS長通道的電流飽和來自通道夾止；載子速度飽和來自輸運。兩者可能同時影響短通道，但名稱相似不能取代機制辨認。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener" aria-label="放大Hall量測與高場速度限制"><img src="assets/figures/15.svg" alt="左方橫向電壓由洛倫茲力與橫向電場平衡產生，右方速度隨電場趨於飽和。" loading="lazy"></a><figcaption>Hall因子、多載子與散射會改變簡單反算；速度曲線為趨勢。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「散射、速度飽和與平均自由程」：說明單載子Hall模型的條件，再指出高場為何不能保持固定遷移率。接著回答：MOSFET進入飽和區，就能直接說所有電子都達到飽和速度嗎？</p></div>

**練習：**MOSFET進入飽和區，就能直接說所有電子都達到飽和速度嗎？

<details><summary>展開解析</summary>

不能。長通道的夾止飽和不要求速度達飽和值；短通道高場速度限制是另一個機制。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
