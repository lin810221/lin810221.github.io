# 有限差分、阻尼Newton與失敗回報

把非線性Poisson離散後，收斂仍需殘差與邊界一起判斷。

## 離散殘差

對均勻網格間距$h$，內部節點方程為：

$$
R_i=u_{i-1}-2u_i+u_{i+1}
+a[p_i-n_i+D_i]=0,\qquad a=\frac{h^2q}{\epsilon_sV_{th}}.
$$

$D_i=N_D-N_A$，$n_i,p_i$此處是第$i$點濃度，與本質濃度符號要依語境分辨。Jacobian的對角為$-2-a(n_i+p_i)$，兩旁為一，形成三對角線性系統。

## 阻尼與數值穩定

每次解Newton修正後先限制步長，再用線搜尋確認規一化殘差下降。初值採空乏近似，但最終電荷使用完整Boltzmann載子，不把初值當答案。近零指數差使用expm1，電中性少數解使用避免相消的形式。

求解到上限或線搜尋失敗時，程式回傳失敗，不輸出看似成功的圖。殘差是明列規一化尺度，不應拿來當絕對電壓誤差。還需用守恆、邊界與網格細化補驗。

實際程式不自動下載外部模擬器，不接受任意外部網表；只在指定教學範圍內求解。這能讓從零學習先聚焦方法與可檢查證據，再決定是否需要完整TCAD工具。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/53.svg" target="_blank" rel="noopener" aria-label="放大實算PN電位與空乏近似"><img src="assets/figures/53.svg" alt="Poisson求解的平滑電位與分段二次空乏近似比較，差異集中在空乏邊界附近。" loading="lazy"></a><figcaption>p側受體為每立方厘米十的十六次方、n側施體為其十倍；1025節點、300K、等溫平衡。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「有限差分、阻尼Newton與失敗回報」：找出近似忽略的可動載子區；比較零點與端點之前先對齊參考。接著回答：Newton步長很小是否足以宣告成功？</p></div>

**練習：**Newton步長很小是否足以宣告成功？

<details><summary>展開解析</summary>

不足。可能是停滯、尺度不當或線搜尋卡住；必須檢查實際方程殘差及守恆與邊界。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
