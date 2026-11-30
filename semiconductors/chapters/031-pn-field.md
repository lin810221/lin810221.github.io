# 空乏區電場、電位與能帶

矩形電荷、三角形電場、分段二次電位，依序可互相檢查。

## 從電荷積分

對p側空乏區：

$$
E(x)=-\frac{qN_A}{\epsilon_s}(x+x_p),\qquad -x_p\le x\le0.
$$

n側為$E(x)=qN_D(x-x_n)/\epsilon_s$。兩段皆非正，場由n指向p；界面電場連續而斜率改變。理想突變摻雜不是一片無限面電荷，因此不能憑「突變」就畫電場跳階。

## 面積是電位差

$$
|E_{max}|=\frac{qN_Ax_p}{\epsilon_s}=\frac{qN_Dx_n}{\epsilon_s},\qquad
V_{bi}-V_A=-\int E\,dx=\frac12|E_{max}|W.
$$

零偏壓教學參數約給$|E_{max}|=4.66\times10^6\,\mathrm{V/m}$。乘寬度再除二，回到約$0.774\,\mathrm V$。三角形若畫成全正卻仍聲稱p到n電位增加，代表符號約定不一致。

電位在每個均勻空間電荷區為二次函數，能帶隨電位反向彎曲；遠端準中性區近似平坦。實際平滑解在空乏邊界仍有少量可動電荷，峰值和邊界位置會與簡化模型略異。比較前要先把電位零點對齊，不能把常數差當成誤差。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener" aria-label="放大反偏擴大空乏區並降低接面電容"><img src="assets/figures/24.svg" alt="反偏越強，空乏寬度增加而每面積電容下降，正偏接近內建障壁時此近似失效。" loading="lazy"></a><figcaption>理想突變接面、固定摻雜與未崩潰；不包含正偏擴散電容。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「空乏區電場、電位與能帶」：指出偏壓正負約定；以面積乘回總電容。接著回答：電場三角形面積的絕對值是0.8 V，電位由p到n升高或降低？</p></div>

**練習：**電場三角形面積的絕對值是0.8 V，電位由p到n升高或降低？

<details><summary>展開解析</summary>

本課p左n右且電場向左，$-\int E\,dx$為正，因此p到n升高0.8 V；電子能帶反向降低。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
