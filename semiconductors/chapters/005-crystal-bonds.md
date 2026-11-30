# 晶體週期、共價鍵與缺陷

原子的重複排列決定能態；缺陷和介面會破壞理想週期。

## 矽的鍵結直覺

單晶矽是鑽石結構，每個矽原子有四個最近鄰，以共價鍵共享價電子。二維鍵結圖只幫助追蹤電子缺位，不是真實平面方格。晶向會影響表面、遷移率、氧化與應變效果；同一材料也不是所有方向完全等效。

熱激發可使電子進入導帶，價帶留下可移動的缺位。缺位不是一顆離開原子的正粒子，而是許多價帶電子填補相鄰缺位的集體結果。這個可計算的正載子描述就是電洞。

## 從週期到能帶

$$
V(\mathbf r+\mathbf R)=V(\mathbf r),\qquad
\psi_{n\mathbf k}(\mathbf r)=u_{n\mathbf k}(\mathbf r)e^{i\mathbf k\cdot\mathbf r}.
$$

$\mathbf R$是晶格平移，$V$是理想週期勢，$u$具有晶格週期，$n$標示能帶。Bloch形式把週期晶體中的波函數分類；它不是說電子像小球沿著每個鍵固定行走。

空位、雜質、晶界與表面可能提供局域態、捕獲載子或增加散射。摻雜是有目的地控制部分雜質，不表示所有缺陷都能用施體受體濃度概括。後面的壽命、介面態與接觸電阻，都會重新遇到「理想週期之外」的問題。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/04.svg" target="_blank" rel="noopener" aria-label="放大晶體週期與共價鍵"><img src="assets/figures/04.svg" alt="二維投影用重複晶格與鍵結示意矽晶體，旁註實際每矽四個最近鄰。" loading="lazy"></a><figcaption>鍵結模型幫助理解電洞；能帶與輸運需要能態描述。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「晶體週期、共價鍵與缺陷」：指出週期性與缺陷位置；說明二維格點不能當作真實鑽石晶格。接著回答：為什麼畫出四個鍵，還不足以計算MOSFET電流？</p></div>

**練習：**為什麼畫出四個鍵，還不足以計算MOSFET電流？

<details><summary>展開解析</summary>

鍵結圖沒有提供能態佔據、速度、散射、幾何、電場與邊界；需要統計、輸運和元件方程。它能解釋電洞來源，但不能替代完整輸運模型。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
