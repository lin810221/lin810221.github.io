# ARCH、GARCH 與長期方差

把新衝擊和過去波動分成兩條來源。

## 核心概念

ARCH 用落後平方殘差描述條件方差。GARCH 再加入落後條件方差，用較少係數表示持續性。常見一階模型允許波動在衝擊後緩慢回歸長期水準。

## 定義與算例

$$
h_{t+1}=\omega+\alpha\varepsilon_t^2+\beta h_t,\qquad \bar h=\frac{\omega}{1-\alpha-\beta}
$$

$\omega>0$、$\alpha,\beta\ge0$、$\alpha+\beta<1$，標準化創新條件方差為一。若 $\omega=0.000005$、$\alpha=0.08$、$\beta=0.87$，長期方差 $0.0001$。用 $h_t=0.0001$ 和 $\varepsilon_t=-0.04$ 得下一期 $0.00022$。

## 判讀與限制

高持續性接近邊界時，長期方差對參數誤差很敏感。模型只用平方殘差，漲跌同幅度反應相同。若資料有不對稱或制度轉折，需用獨立樣本檢查擴充是否有改善。

## 操作與核對

使用相同衝擊，在兩組候選參數下計算衝擊後各日的方差。若想只比較回復速度，先用方差目標調整截距，讓兩組長期方差相同。當次日不再出現大衝擊時，沿時間看預測逐步回到長期值的速度。若任一組的持續性不符合本課假設，先標記超出模型適用條件，再討論別種描述。

把時間順序畫成更新鏈，先列觀測前的預測方差，再列殘差到來後的更新。保存初始值、固定參數、最新方差和持續性；讓同一個大衝擊在不同模型下可重播。

## 圖解與練習

<figure class="risk-figure"><a href="assets/figures/05.svg"><img src="assets/figures/05.svg" alt="單次下跌四個百分點推高下一日波動，之後逐步降低。" loading="lazy"></a><figcaption>先觀察殘差再更新下一日；初始1%，衰減0.94。</figcaption></figure>

找出衝擊日後的預測峰值。 在其他條件相同下，增加 beta 如何影響衰減？

<details><summary>展開解析</summary>

提高過去方差的權重並提高持續性。需一起檢查平穩條件及長期方差。

</details>

## 原始來源

[Bollerslev，GARCH 原論文](https://public.econ.duke.edu/~boller/Published_Papers/joe_86.pdf)。1986，條件變異數遞迴、持續性與平穩性。

接著讀 [GARCH 校準、方差目標與診斷](#015-garch-calibration)。先固定搜尋範圍，再排序訓練期似然。
