# 連續方程與載子守恆

電流流入流出、生成與復合共同決定局部載子累積。

## 電子與電洞的符號不同

$$
\frac{\partial n}{\partial t}=\frac1q\nabla\cdot\mathbf J_n+G-U,\qquad
\frac{\partial p}{\partial t}=-\frac1q\nabla\cdot\mathbf J_p+G-U.
$$

$G$是額外成對生成率，$U$是相對平衡的淨復合率；這裡已把平衡生成復合抵消。若另用總復合率，必須同時包含總生成，不能重複計算。電流散度前的相反符號來自電子負電荷。

## 五個基本未知量

漂移擴散元件模型通常聯立電位、電子濃度、電洞濃度與兩種電流，再加入Poisson、兩個輸運式和兩個連續式。接觸、表面與材料介面提供邊界；只有方程而沒有邊界不會得到唯一元件解。

一維穩態、沒有額外生成與淨復合時，電子與電洞電流各為空間常數。有復合時，個別電流可以轉換；對成對復合與穩態總傳導電流則仍守恆。暫態還需把位移電流一併納入總端電流。

本課DeviceBench只解熱平衡Poisson，濃度由Boltzmann關係取得，因此沒有解任意偏壓下兩個連續方程。它能驗證平衡剖面與守恆，不能用來宣稱已預測二極體正偏電流或切換波形。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener" aria-label="放大準費米能階分離表示非平衡"><img src="assets/figures/18.svg" alt="導帶價帶間有電子與電洞兩個準費米能階，分離量與np偏離平衡相關。" loading="lazy"></a><figcaption>圖為均勻區；真實元件的準費米梯度還決定電流。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「連續方程與載子守恆」：比較平衡共用EF與非平衡兩條準費米線，勿把線的分離直接當端電壓。接著回答：有復合時電子電流沿位置減少，就一定違反電荷守恆嗎？</p></div>

**練習：**有復合時電子電流沿位置減少，就一定違反電荷守恆嗎？

<details><summary>展開解析</summary>

不一定；電子與電洞電流可因成對復合而重新分配。穩態總電流及暫態含位移電流的總端電流才是完整守恆檢查。

</details>

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
