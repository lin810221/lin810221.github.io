# 動量空間、群速度與有效質量

能帶曲率連接量子能態與可用的平均運動模型。

## 橫軸先看清楚

能帶色散圖的橫軸是波向量$k$，接面能帶圖的橫軸則是位置$x$。前者談能態與動量，後者談空間中帶邊如何改變；兩者不能直接疊成同一座標。

在一維能谷附近採拋物線近似：

$$
E(k)\approx E_C+\frac{\hbar^2(k-k_0)^2}{2m^*},\qquad
v_g=\frac1\hbar\frac{dE}{dk},\qquad
\frac1{m^*}=\frac1{\hbar^2}\frac{d^2E}{dk^2}.
$$

$m^*$是此方向的曲率有效質量，$\hbar=h/(2\pi)$，$k_0$是谷底位置。較大曲率對應較小有效質量；但遷移率還依散射時間，不可只用質量排名。

## 模型的使用邊界

三維晶體的質量通常是張量；多個能谷與價帶也有不同性質。態密度有效質量和導電有效質量是不同加權定義，不能隨意互換。若簡化散射時間固定，低場可寫$\mu=q\tau_m/m^*$；把有效質量減半而散射時間不變，遷移率才會加倍。

高能載子可能離開拋物線近似，奈米侷限改變能階，強場下分布也不再靠近局部平衡。這些情況應提升模型層次，而不是把同一個常數質量硬套到底。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/06.svg" target="_blank" rel="noopener" aria-label="放大能帶曲率與直接／間接躍遷"><img src="assets/figures/06.svg" alt="直接導帶谷與價帶頂同k；間接導帶谷移向另一k，躍遷需額外聲子動量。曲率決定相應有效質量。" loading="lazy"></a><figcaption>示意拋物線；間接能隙需另將導帶谷沿k平移。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「動量空間、群速度與有效質量」：分辨此圖橫軸k與能帶彎曲圖橫軸x；比較曲率和有效質量。接著回答：有效質量小的材料一定有較高遷移率嗎？</p></div>

**練習：**有效質量小的材料一定有較高遷移率嗎？

<details><summary>展開解析</summary>

不一定。$\mu=q\tau_m/m^*$只在指定近似下成立；散射時間、能谷、非拋物性與介面品質可能抵消質量優勢。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
