# 費米分布與Boltzmann近似

費米能階是一個統計能量尺度，不是電子實際排隊的軌道。

## 機率在費米能階為一半

$$
f(E)=\frac1{1+\exp[(E-E_F)/(k_BT)]}.
$$

$E_F$是熱平衡費米能階，$k_B$是Boltzmann常數，$T$是絕對溫度。能量和熱能需使用同一單位。300K時$k_BT$約$0.02585\,\mathrm{eV}$，並不是$0.02585\,\mathrm V$；除以$q$後才得到熱電壓。

當$E=E_F$，佔據為一半；這不表示費米能階一定有允許能態。在能隙中的$E_F$仍有統計意義，只是理想體材料該能量沒有相應延伸態。

## 低佔據才近似指數

$$
E-E_F\gg k_BT\quad\Rightarrow\quad f(E)\approx e^{-(E-E_F)/(k_BT)}.
$$

若能量高於費米能階三個熱能，精確機率約$0.0474$，指數近似約$0.0498$，相對差約5%；高出五個熱能時差約0.67%。「差三個熱能」只是容許誤差的經驗門檻，不是突然出現的物理開關。

互動實驗固定費米能階比較不同溫度的分布。真實固定摻雜材料升溫時，費米能階也會隨電中性條件改變；不能把滑桿示意當成完整變溫載子求解。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/08.svg" target="_blank" rel="noopener" aria-label="放大費米分布與溫度"><img src="assets/figures/08.svg" alt="在費米能階機率為二分之一；溫度越高轉折越平滑，深尾才適合Boltzmann近似。" loading="lazy"></a><figcaption>固定EF的分布比較；不代表固定摻雜材料的EF不隨溫度改變。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「費米分布與Boltzmann近似」：在EF處讀值，再找出遠離EF且低佔據的區域。接著回答：費米能階位於能隙時，該能量有一半的導電電子嗎？</p></div>

**練習：**費米能階位於能隙時，該能量有一半的導電電子嗎？

<details><summary>展開解析</summary>

沒有。機率需乘態密度；理想能隙的延伸態密度為零，並不因$f(E_F)=1/2$就產生該能量的自由載子。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
