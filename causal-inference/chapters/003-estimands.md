# ATE、ATT、ATC、CATE與不同族群

效果的名稱說明平均誰；換了權重就可能換了問題。

## 常見目標各自定義
對可比較的二元處置，常見平均目標為
$$
\operatorname{ATE}=\mathbb E[Y(1)-Y(0)],\qquad
\operatorname{ATT}=\mathbb E[Y(1)-Y(0)\mid A=1],
$$
$$
\operatorname{ATC}=\mathbb E[Y(1)-Y(0)\mid A=0],\qquad
\tau(x)=\mathbb E[Y(1)-Y(0)\mid X=x].
$$
$X$是處置前特徵，$\tau(x)$是CATE，仍是某群人的平均，不是可觀察的個體效果。若用非負函數$h(X)$定義另一個目標分布，則
$$
\tau_h=\frac{\mathbb E[h(X)\tau(X)]}{\mathbb E[h(X)]},\qquad \mathbb E[h(X)]>0.
$$
重疊族群常取$h(x)=e(x)(1-e(x))$，其中$e(x)$是傾向分數，得到ATO。
## 異質效果的算例與選擇
若兩層效果分別1與3，族群各半時ATE為2；若處置者八成在高效果層，ATT為2.6。兩個值都可正確，不能把差異一律叫方法偏誤。效果同質時多個目標可能相同，但這是額外性質。
目標應由問題決定：評估現有接受者、擴大到全體、或只討論具共同支撐的人，各有不同政策意義。有限樣本平均、超母體平均及來源樣本所代表的族群也需分開；不能在刪人或換權重之後，仍沿用原本的ATE標籤而不說明。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/03.svg" target="_blank" rel="noopener" aria-label="放大ATE、ATT與ATO有不同的平均對象"><img src="assets/figures/03.svg" alt="同一個異質效果模型按族群、已處置和重疊權重平均，真值因此不同。" loading="lazy"></a><figcaption>三個真值來自明列四個基線分層的機率模型；不是三種方法應估出同一數字。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「ATE、ATT、ATC、CATE與不同族群」：比較三根柱，指出權重改變而非計算失誤。再用本節條件回答：兩方法分別估ATT與ATE，數字不一樣是否必有一個算錯？</p></div>

**練習：**兩方法分別估ATT與ATE，數字不一樣是否必有一個算錯？

<details><summary>展開解析</summary>

不一定。異質效果且處置者的基線組成不同時，兩個目標本來就不同；應先核對平均對象與權重。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://miguelhernan.org/whatifbook)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
