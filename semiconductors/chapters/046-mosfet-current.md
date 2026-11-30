# 由電荷片推導長通道I–V

把局部電荷乘漂移速度，沿通道積分就得到區域公式。

## 線性區積分

以電子電荷片幅值與低場遷移率，穩態電流沿通道相同。積分得：

$$
I_D=\beta[(V_{GS}-V_T)V_{DS}-V_{DS}^2/2],\qquad
\beta=\mu_n C_{ox}\frac WL.
$$

條件為$0\le V_{DS}<V_{GS}-V_T$且強反轉、長通道、漸變通道、固定遷移率。$W,L$分別是有效通道寬與長，$C_{ox}$是每面積量。

## 夾止後的理想飽和

$$
V_{DS,sat}=V_{GS}-V_T,\qquad
I_{D,sat}=\frac\beta2(V_{GS}-V_T)^2.
$$

夾止不是通道斷路，載子仍經高場區被收集。若$\beta=1\,\mathrm{mA/V^2}$、門檻$0.7\,\mathrm V$、閘源$1.5\,\mathrm V$，汲源$0.4\,\mathrm V$得$0.24\,\mathrm{mA}$；到$0.8\,\mathrm V$及以上，理想值$0.32\,\mathrm{mA}$。

真實飽和曲線通常有斜率，也有遷移率退化、速度限制、串聯電阻與自熱。這些不是隨手把平方項改成某個指數就能唯一辨識；先知道主導機制再選模型。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener" aria-label="放大長通道輸出曲線與夾止"><img src="assets/figures/35.svg" alt="三條不同閘源電壓的電流先增加再進入理想夾止飽和，飽和電流不等於零。" loading="lazy"></a><figcaption>門檻0.7伏特、轉導係數每平方伏特1毫安；長通道、固定遷移率、忽略調變。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「由電荷片推導長通道I–V」：逐條找VDS等於過驅的轉折，說明夾止後載子仍可流向汲極。接著回答：本例VDS從0.8增加到1.2 V，理想長通道電流為何不再增加？</p></div>

**練習：**本例VDS從0.8增加到1.2 V，理想長通道電流為何不再增加？

<details><summary>展開解析</summary>

已進入夾止飽和，理想模型忽略通道長度調變與其他非理想項，因此維持0.32 mA；實際元件通常仍有輸出斜率。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py mosfet`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
