# BJT操作區、Ebers–Moll與端電流

用兩接面偏壓分類，再用相互耦合模型保留守恆。

## 操作區由接面判定

NPN正向主動：BE正偏、BC反偏；飽和：兩者皆正偏；截止：兩者未顯著正偏；反向主動則角色交換。BJT飽和不是MOS的夾止飽和，名稱相同但物理不同。

## 一組一致的端點約定

令$I_E$由發射極流出、$I_C,I_B$流入，並令兩接面二極體電流幅值為：

$$
I_F=I_{ES}(e^{V_{BE}/V_{th}}-1),\quad
I_R=I_{CS}(e^{V_{BC}/V_{th}}-1),
$$
$$
I_C=\alpha_FI_F-I_R,\qquad
I_E=I_F-\alpha_RI_R,\qquad I_B=I_E-I_C.
$$

理想Ebers–Moll還有互易條件$\alpha_FI_{ES}=\alpha_RI_{CS}$。若改用全部流入為正，發射極符號需同步改。這些式描述互相耦合的接面，不是獨立兩二極體相加。

當BC也正偏，集電流不再只由BE指數式控制，基極兩端都有注入與儲存。強迫用固定$\beta$乘基電流可能得到錯誤操作點。實際模型還有串聯電阻、Early、高注入和動態電荷，需依問題補上。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大Early效應與飽和儲存分開看"><img src="assets/figures/42.svg" alt="集極反偏縮窄有效基極提高電流，而飽和時兩接面正偏造成額外儲存。" loading="lazy"></a><figcaption>操作區依接面偏壓判定；BJT飽和與MOSFET飽和含義不同。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「BJT操作區、Ebers–Moll與端電流」：對兩種情況各列出偏壓與機制，勿把大電流一律叫主動區。接著回答：NPN的基射電壓0.75伏特、基集電壓0.2伏特，應先判作哪個區域？</p></div>

**練習：**NPN的基射電壓0.75伏特、基集電壓0.2伏特，應先判作哪個區域？

<details><summary>展開解析</summary>

兩接面都正偏，屬飽和方向的操作；是否強烈注入仍依電流與參數，但不能當成BC反偏的正向主動區。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
