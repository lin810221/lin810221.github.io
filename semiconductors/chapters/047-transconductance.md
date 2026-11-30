# gm、輸出電阻與通道長度調變

小訊號參數是指定工作點和固定條件下的偏導數。

## 兩個不同方向的斜率

$$
g_m=\left.\frac{\partial I_D}{\partial V_{GS}}\right|_{V_{DS},V_{BS}},\qquad
g_{ds}=\left.\frac{\partial I_D}{\partial V_{DS}}\right|_{V_{GS},V_{BS}},\qquad r_o=1/g_{ds}.
$$

$g_m,g_{ds}$單位都是西門子。長通道平方律飽和給$g_m=\beta V_{ov}=2I_D/V_{ov}$。若$\beta=1\,\mathrm{mA/V^2}$、$V_{ov}=0.8\,\mathrm V$，轉導$0.8\,\mathrm{mS}$。

## 簡化輸出斜率

$$
I_D\approx I_{D0}(1+\lambda V_{DS}),\qquad
g_{ds}\approx\lambda I_{D0}.
$$

$\lambda$是指定區段的調變參數，並非普遍材料常數。若$\lambda=0.05\,\mathrm{V^{-1}}$、$I_{D0}=0.32\,\mathrm{mA}$，輸出電阻約$62.5\,\mathrm{k\Omega}$。把實際$I_D$直接代$1/(\lambda I_D)$是常見近似，精確程度依小調變條件。

MOS電容與重疊寄生會讓高頻響應偏離純電阻電流源模型；轉導也隨偏壓、溫度與體效應改變。想接上放大器設計時，請跨讀類比課的偏壓、頻率與回授；本課專注這些等效參數的物理來源。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener" aria-label="放大小訊號是工作點附近的斜率"><img src="assets/figures/36.svg" alt="轉導為固定汲電壓時電流對閘壓的斜率，輸出電導為固定閘壓的另一方向斜率。" loading="lazy"></a><figcaption>在理想長通道飽和gds為零；真實元件通常有限。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「gm、輸出電阻與通道長度調變」：先說明哪個端電壓保持不動，再判斷gm和ro的單位。接著回答：轉導等於直流汲電流除以閘源電壓嗎？</p></div>

**練習：**轉導等於直流汲電流除以閘源電壓嗎？

<details><summary>展開解析</summary>

不等於。gm是固定其他端電壓時的局部導數；在平方律飽和為$2I_D/(V_{GS}-V_T)$，不是直流比值。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
