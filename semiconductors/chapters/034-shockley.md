# Shockley電流與理想因子

0.7V不是二極體的物理開關，電流取決於面積、參數與操作條件。

## 從兩側少數載子斜率得到總電流

$$
J=J_s(e^{V_A/(\eta V_T)}-1),\qquad
J_s=q n_i^2\left(\frac{D_n}{L_nN_A}+\frac{D_p}{L_pN_D}\right).
$$

第二式為理想長區、低注入擴散模型，對應$\eta=1$。第一式以$\eta$容納某些區段的經驗斜率，不代表任何失真都能靠固定理想因子完整描述。空乏區復合、高注入、串聯電阻、接觸與溫度都會改變曲線。

## 算電流時交代Js

取300K、$J_s=10^{-8}\,\mathrm{A/m^2}$、$\eta=1$，$V_A=0.5\,\mathrm V$給$J\approx2.51\,\mathrm{A/m^2}$。換面積才能得到總電流。同樣0.5V對不同面積和飽和電流，結果可差很多。

理想正偏在電流遠大於飽和值時，每十倍電流約增加$59.5\,\mathrm{mV}$乘理想因子。若量測斜率顯著變平或變陡，先檢查操作區和串聯壓降，不要把同一指數式一直外推。

反偏式趨向$-J_s$，但未包括實際生成、表面漏電與崩潰。負電壓很大仍吐出常數，不代表真實元件不會崩潰。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener" aria-label="放大二極體電流不是固定0.7V開關"><img src="assets/figures/26.svg" alt="理想Shockley電流隨正偏指數增加，反偏趨向小飽和電流，未含崩潰。" loading="lazy"></a><figcaption>飽和電流密度為每平方米十的負八次方安培、理想因子一、300K；僅用於教學。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「Shockley電流與理想因子」：選一個電流門檻再讀電壓；解釋材料、面積與溫度會改變讀值。接著回答：正偏增加約60 mV，電流是否在任何情況都十倍？</p></div>

**練習：**正偏增加約60 mV，電流是否在任何情況都十倍？

<details><summary>展開解析</summary>

只有300K、理想因子約一、擴散主導、正偏電流遠大於Js且串聯電阻等可忽略的區段，才約為十倍。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py diode`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
