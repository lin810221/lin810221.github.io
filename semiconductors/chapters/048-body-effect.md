# 體效應、PMOS與操作區檢查

第四端改變空乏電荷；極性轉換要一致，不能只改電流正負。

## 源體反偏提高NMOS門檻

$$
V_T(V_{SB})=V_{T0}+\gamma[\sqrt{2\phi_F+V_{SB}}-\sqrt{2\phi_F}],\qquad
\gamma=\frac{\sqrt{2q\epsilon_sN_A}}{C_{ox}}.
$$

以p型體、$V_{SB}\ge0$、均勻摻雜與經典空乏近似為例。源體反偏加深空乏，閘極需要額外電壓才能建立相同反轉條件。體效應不是閘氧化層突然變厚。

教學參數$N_A=10^{16}\,\mathrm{cm^{-3}}$、氧化層$10\,\mathrm{nm}$給$\gamma\approx0.167\,\mathrm{V^{1/2}}$。從$V_{SB}=0$增加到1V，門檻約增加$0.078\,\mathrm V$。若源體被正偏，體二極體與注入會使此式不適用。

## PMOS與區域先用幅值檢查

PMOS通常用$V_{SG},V_{SD}$和門檻幅值判斷導通與飽和，再回到既定端電流方向標符號。不要把NMOS所有式中只把電流變負，卻保持不相容的電壓定義。

每次判區域先確認源體接面、過驅正負、汲源方向與是否強反轉；接著才用長通道式。真實短通道門檻也依抽取方法與汲電壓，本節的簡單體效應不包含全部二維靜電。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener" aria-label="放大小訊號是工作點附近的斜率"><img src="assets/figures/36.svg" alt="轉導為固定汲電壓時電流對閘壓的斜率，輸出電導為固定閘壓的另一方向斜率。" loading="lazy"></a><figcaption>在理想長通道飽和gds為零；真實元件通常有限。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「體效應、PMOS與操作區檢查」：先說明哪個端電壓保持不動，再判斷gm和ro的單位。接著回答：NMOS源極電位提高而體固定，若閘極電位不變，電流會受到哪兩項影響？</p></div>

**練習：**NMOS源極電位提高而體固定，若閘極電位不變，電流會受到哪兩項影響？

<details><summary>展開解析</summary>

閘源電壓下降，同時源體反偏增加使門檻升高，兩者通常都降低過驅；還需確認汲源電壓與操作區。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py mos`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
