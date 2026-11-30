# 濃度、面密度與SI換算

很多看似物理錯誤，其實源自長度次方與每面積量混用。

## 從厘米轉到米

半導體常用每立方厘米表示濃度、平方厘米每伏秒表示遷移率。Poisson求解器若使用米與法拉每米，就必須先全部換成SI：

$$
1\,\mathrm{cm^{-3}}=10^6\,\mathrm{m^{-3}},\qquad
1\,\mathrm{cm^2/(V\,s)}=10^{-4}\,\mathrm{m^2/(V\,s)}.
$$

例如$10^{16}\,\mathrm{cm^{-3}}$是$10^{22}\,\mathrm{m^{-3}}$；$1350\,\mathrm{cm^2/(V\,s)}$是$0.135\,\mathrm{m^2/(V\,s)}$。濃度乘錯一百而非一百萬，會讓空乏寬度、電流與Debye長度全部錯誤。

## 體量、面量與總量

$$
N_s=\int n(x)\,dx,\qquad Q_s=q\int[p(x)-n(x)+N_D^+(x)-N_A^-(x)]\,dx.
$$

$n,p$是體濃度；$N_s$是面密度；$Q_s$是帶符號的每面積電荷，單位為$\mathrm{C/m^2}$。均勻$10^{22}\,\mathrm{m^{-3}}$乘$10\,\mathrm{nm}$厚度得到$10^{14}\,\mathrm{m^{-2}}$，再乘正基本電荷約$1.602\times10^{-5}\,\mathrm{C/m^2}$；若是電子電荷需加負號。

電容也要分清楚總電容$C$與每面積電容$C/A$。後續MOS式以$C_{ox}$表示每面積氧化層電容，除非明說總量。每次抄公式先記單位，能大幅減少隱藏錯誤。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/02.svg" target="_blank" rel="noopener" aria-label="放大單位不是裝飾：先轉為SI"><img src="assets/figures/02.svg" alt="濃度每立方厘米乘一百萬，遷移率平方厘米每伏秒乘萬分之一，長度微米乘百萬分之一。" loading="lazy"></a><figcaption>數值工具內部統一SI；課文仍會標示常用半導體單位。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「濃度、面密度與SI換算」：逐一檢查長度的次方，避免濃度、面密度和體密度混用。接著回答：將每平方厘米20奈法拉換成每平方米法拉，再求面積100平方微米的總電容。</p></div>

**練習：**將每平方厘米20奈法拉換成每平方米法拉，再求面積100平方微米的總電容。

<details><summary>展開解析</summary>

$20\,\mathrm{nF/cm^2}=2\times10^{-4}\,\mathrm{F/m^2}$。面積$100\,\mathrm{\mu m^2}=10^{-10}\,\mathrm{m^2}$，總電容$2\times10^{-14}\,\mathrm F=20\,\mathrm{fF}$。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
