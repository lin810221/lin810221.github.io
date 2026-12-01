# CMP原理與Preston關係

化學改質與機械接觸共同移除材料，局部壓力和圖案會改變結果。

## 一階移除模型

$$
R_{CMP}\approx K_PPV,\qquad x_{removed}\approx R_{CMP}t.
$$

$P$是壓力，$V$是相對速度，$K_P$是對應材料、墊和漿料條件的係數。壓力兩倍且其他不變時，一階模型預測速率兩倍，但真實接觸、溫度與反應可能改變，不能無限外推。

漿料、顆粒、表面反應、墊粗糙與conditioning影響去除與缺陷。高點先接觸有助平坦化，卻不代表所有位置以相同速率移除。

## 停點也是整合問題

若需要移除100nm，名目速率每分鐘50nm，理想時間2分鐘；實際還要看片內與局部圖案分布、端點和過拋。把時間加長可清殘膜，也會增加下層損失、金屬凹陷與刮傷風險。

CMP後清洗去除漿料與殘留，同時需防腐蝕和表面改變。平坦度、厚度、粗糙、粒子與電性應按不同目的驗收，而不是只看鏡面反光。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/34.svg" target="_blank" rel="noopener" aria-label="放大CMP是化學與機械共同移除"><img src="assets/figures/34.svg" alt="拋光墊、漿料與晶圓接觸，壓力、相對速度與表面反應一起決定移除。" loading="lazy"></a><figcaption>Preston關係只是一階速率模型，不能取代局部圖案、漿料與墊狀態的校準。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「CMP原理與Preston關係」：指出高點先接觸與化學改質，說明純機械磨削不是完整CMP。再檢查：壓力增加兩倍，是否保證實際CMP速率和品質都改善兩倍？</p></div>

**練習：**壓力增加兩倍，是否保證實際CMP速率和品質都改善兩倍？

<details><summary>展開解析</summary>

不保證。Preston只是局部一階模型，化學、接觸與缺陷可能改變，品質也不是單一速率。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
