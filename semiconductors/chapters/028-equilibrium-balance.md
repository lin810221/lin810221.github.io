# 漂移與擴散如何在平衡抵消

水平費米線與有內建電場並不衝突。

## 直接代回輸運式

同材質、等溫、平衡且非簡併時，電子濃度和電位滿足：

$$
\frac{dn}{dx}=\frac{n}{V_T}\frac{d\psi}{dx}=-\frac{nE}{V_T}.
$$

代入電子漂移擴散式，並用Einstein關係：

$$
J_n=qn\mu_nE+qD_n\frac{dn}{dx}
=qnE\left(\mu_n-\frac{D_n}{V_T}\right)=0.
$$

電洞可用相反濃度依賴得到同樣結論。平衡時每種載子的淨電流為零，不只是電子與電洞的總和恰好抵消。

## PN方向檢查

p在左、n在右，電子濃度向右增加，因此電子粒子擴散向左，電子擴散傳統電流向右。內建場向左，電子漂移傳統電流向左。兩者相等反向。電洞也各有自己的平衡。

數值網格若分別用粗略差分算兩個大電流再相減，可能產生虛假殘差。專題使用滿足Boltzmann關係的平衡檢查與Scharfetter–Gummel面通量驗證，減少把離散誤差誤認成實際漏電的風險。這是平衡檢查，並未解一般偏壓電流。

內建場能重新分配載子，但在熱平衡無法持續輸出淨功；若出現電流，需有外加偏壓、光照、溫差或其他非平衡來源。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大平衡不代表漂移與擴散各自為零"><img src="assets/figures/21.svg" alt="電子濃度梯度造成擴散，其傳統電流與內建場造成的漂移電流恰好抵消。" loading="lazy"></a><figcaption>平衡時電子與電洞各自的淨電流均為零。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「漂移與擴散如何在平衡抵消」：各畫一次電子粒子流與傳統電流，再檢查總電流為零。接著回答：平衡接面有電場，為何不能只用Ohm式算出持續流動的電流？</p></div>

**練習：**平衡接面有電場，為何不能只用Ohm式算出持續流動的電流？

<details><summary>展開解析</summary>

因為濃度不均勻同時產生擴散電流，與漂移恰好抵消。只保留漂移項忽略了平衡所需的另一半。

</details>

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
