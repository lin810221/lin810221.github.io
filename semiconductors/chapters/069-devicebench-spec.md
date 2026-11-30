# DeviceBench：模型規格與資料契約

先讓可重現的輸入輸出與邊界明確，再看求解器。

## 本專題實際解什麼

一維突變矽PN、等溫300K、完全游離、非簡併、熱平衡；取$n_i=10^{16}\,\mathrm{m^{-3}}$、$N_A=10^{22}$、$N_D=10^{23}\,\mathrm{m^{-3}}$、$\epsilon_s=11.7\epsilon_0$。區域從$-1.2$到$1.2\,\mathrm{\mu m}$，兩端設遠端中性電位。

$$
u=\psi/V_{th},\qquad n=n_i e^u,\qquad p=n_i e^{-u},\qquad
u_{bulk}=\operatorname{asinh}\frac{N_D-N_A}{2n_i}.
$$

此處電位參考選為本質能階對應的位置，與任意把左端設零只差常數。接面零位置的節點以左右半控制體的摻雜平均處理，避免離散界面偏到某一側。

## 產物可以檢查什麼

CSV分別保存節點位置、電位、電子、電洞和淨摻雜；電場放在相鄰節點中點。摘要記參數、殘差、Gauss守恆、網格誤差與來源雜湊；manifest記輸出原始位元組雜湊。

沒有外加偏壓、電流連續方程、簡併、量子、自熱或硬體量測。瀏覽器最後一個實驗重播已記錄解，變更輸入不會偷偷重新執行Python；要重算需下載完整程式包。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/52.svg" target="_blank" rel="noopener" aria-label="放大DeviceBench：先定義再驗證"><img src="assets/figures/52.svg" alt="模型參數與邊界進入Poisson求解，再用守恆、殘差與網格比較驗收。" loading="lazy"></a><figcaption>程式、CSV、來源雜湊與重現命令一併下載。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「DeviceBench：模型規格與資料契約」：逐一說出測試可以否定哪種錯誤；殘差小是否代表模型必然正確。接著回答：為何電場CSV與電位CSV列數不同？</p></div>

**練習：**為何電場CSV與電位CSV列數不同？

<details><summary>展開解析</summary>

電位在節點，電場以相鄰節點差分放在邊中點；N個節點只有N-1個邊電場。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
