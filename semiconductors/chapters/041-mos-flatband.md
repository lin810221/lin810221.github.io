# MOS堆疊、平帶與電壓分配

閘電壓不會全部落在半導體，氧化層和功函數也要計入。

## 先定義p型體、n通道案例

本章體接點設零，$\psi_s$為表面相對體區電位，$Q_s$是半導體每面積淨電荷，$C_{ox}$是每面積氧化層電容：

$$
C_{ox}=\frac{\epsilon_{ox}}{t_{ox}},\qquad
V_G=V_{FB}+\psi_s-\frac{Q_s}{C_{ox}}.
$$

理想情況$V_{FB}$由金屬與半導體功函數差決定；若有等效固定氧化層電荷$Q_{ox}$，常寫$V_{FB}=\phi_{ms}-Q_{ox}/C_{ox}$。此處$\phi_{ms}$使用伏特，$Q_{ox}$的位置與分布簡化成等效項。

## 平帶不等於永遠零閘壓

平帶時$\psi_s=0$，理想半導體總電荷為零。因功函數與固定電荷，平帶電壓可不為零。氧化層電場與閘半導體電荷關係還需介面邊界，不能只看一條水平能帶就省略所有電荷。

若$\epsilon_{ox}=3.9\epsilon_0$、厚度$10\,\mathrm{nm}$，$C_{ox}\approx0.00345\,\mathrm{F/m^2}$。當$Q_s=-0.001\,\mathrm{C/m^2}$，氧化層電壓項約$0.290\,\mathrm V$。這顯示控制表面位能前，必須先支付氧化層壓降。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener" aria-label="放大MOS電容：閘極、氧化層、半導體"><img src="assets/figures/31.svg" alt="垂直層狀結構顯示閘極、氧化層、半導體與體接點；介面電荷和氧化層電場分開。" loading="lazy"></a><figcaption>圖非厚度比例；理想模型先忽略固定電荷與介面陷阱。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「MOS堆疊、平帶與電壓分配」：沿垂直位置追蹤電位下降，指出氧化層與半導體電壓之和。接著回答：閘電壓為零是否一定平帶？</p></div>

**練習：**閘電壓為零是否一定平帶？

<details><summary>展開解析</summary>

不一定。只有平帶電壓恰為零且相關理想條件成立時才如此；功函數差、固定電荷與介面態都可能改變平帶。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py mos`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
