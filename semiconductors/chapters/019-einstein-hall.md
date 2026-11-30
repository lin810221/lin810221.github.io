# Einstein關係與Hall量測

熱統計連接擴散與遷移率；Hall提供另一個載子觀察角度。

## 同一局部平衡的兩個輸運係數

$$
\frac{D_n}{\mu_n}=\frac{D_p}{\mu_p}=V_T=\frac{k_BT}{q}.
$$

這是非簡併、熱平衡附近的Einstein關係。300K時$V_T\approx0.02585\,\mathrm V$，若$\mu_n=0.135\,\mathrm{m^2/(V\,s)}$，得到$D_n\approx0.00349\,\mathrm{m^2/s}$。簡併載子需廣義關係，強場非局部輸運也不能直接套用。

## Hall係數的條件

$$
R_H\approx-\frac1{qn}\quad\text{電子單載子},\qquad
R_H\approx\frac1{qp}\quad\text{電洞單載子}.
$$

在指定電流與磁場幾何下，橫向電壓的符號能提供載子種類資訊；還需要Hall散射因子、厚度與接觸幾何。把Hall遷移率等同漂移遷移率，需要相應假設。

例如單電子模型$n=10^{22}\,\mathrm{m^{-3}}$給$R_H\approx-6.24\times10^{-4}\,\mathrm{m^3/C}$。若電子與電洞同時重要，Hall係數依兩者濃度與遷移率的不同權重組成，不能只拿負號就反推出唯一電子濃度。

實驗應交代磁場方向、電流方向、端點定義與偏移消除。這些幾何條件沒有寫清楚，單看電壓正負容易誤判。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener" aria-label="放大Hall量測與高場速度限制"><img src="assets/figures/15.svg" alt="左方橫向電壓由洛倫茲力與橫向電場平衡產生，右方速度隨電場趨於飽和。" loading="lazy"></a><figcaption>Hall因子、多載子與散射會改變簡單反算；速度曲線為趨勢。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「Einstein關係與Hall量測」：說明單載子Hall模型的條件，再指出高場為何不能保持固定遷移率。接著回答：將遷移率換成SI後，Einstein計算得到的擴散係數應是什麼單位？</p></div>

**練習：**將遷移率換成SI後，Einstein計算得到的擴散係數應是什麼單位？

<details><summary>展開解析</summary>

$\mathrm{m^2/s}$。遷移率乘熱電壓，伏特消去；若最後還保留厘米平方就代表換算或標籤不一致。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
