# 高介電金屬閘與gate-first／gate-last

閘堆疊材料和高溫步驟順序，決定介面與功函數是否能被保住。

## 電容相同不代表材料相同

$$
EOT\approx\sum_i t_i\frac{\epsilon_{SiO_2}}{\epsilon_i}.
$$

這是理想串聯平板層的等效氧化層厚度；不自動包含量子電容、介面陷阱與電荷重心。高介電層可用較厚實體膜取得相近電容，但障壁、陷阱、應力和散射仍需評估。

## 替換閘的整合直覺

Gate-first先形成需要保留的閘堆疊，承受後續條件；gate-last或RMG先用假閘保留空間，完成部分高熱步驟後再移除並形成最終閘。這能避開部分熱限制，卻增加選擇移除、介面準備、填充與平坦化挑戰。

若假閘移除損傷通道，後面再放完美高介電膜也不能自動修復。多種工作函數金屬與n／p元件選擇，更需要材料和遮罩的整合控制。

教學例：高介電層相對介電常數20、厚5nm，再串0.5nm二氧化矽介面層，EOT約1.475nm。忽略介面層就會高估可用電容。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大Gate-last：假閘移除與替換金屬閘"><img src="assets/figures/40.svg" alt="先保留假閘承受部分高溫步驟，平坦化後移除假閘並填入閘堆疊。" loading="lazy"></a><figcaption>Gate-first與gate-last各有熱與介面取捨；順序需看完整整合方案。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「高介電金屬閘與gate-first／gate-last」：指出假閘移除留下的空間，以及哪些表面必須在替換時保持乾淨。再檢查：Gate-last是否表示所有熱問題都解決了？</p></div>

**練習：**Gate-last是否表示所有熱問題都解決了？

<details><summary>展開解析</summary>

沒有。前後仍有材料反應、介面、填充、熱與可靠度取捨，只是重排部分限制。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
