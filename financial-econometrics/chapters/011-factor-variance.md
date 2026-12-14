# 因子風險與個別風險

預測拆解要看殘差是否仍與因子相依。

## 核心概念

因子模型能把組合風險分解成共同因子與個別殘差。估計期 OLS 正交是代數性質，樣本外相關和不同資產的殘差共變異仍須查。主題集中時，即使持有很多名稱，可能仍押同一個因子。

## 定義與算例

$$
\operatorname{Var}(R)=\beta^2\operatorname{Var}(F)+\operatorname{Var}(\varepsilon)+2\beta\operatorname{Cov}(F,\varepsilon)
$$

$\beta$ 為固定暴險，$F$ 和 $\varepsilon$ 有有限方差。若兩者不相關，$\beta=1.2$、因子標準差 $1\%$、殘差標準差 $0.5\%$，合計標準差 $1.3\%$。若相關項非零，需加上相應共變異。

## 判讀與限制

在多資產情況保留因子共變異矩陣及殘差矩陣。壓力期可另外指定因子相關和 beta 變化；回歸係數描述樣本關係，不能直接讀成介入因果效果。

## 操作與核對

自己做一組共同因子和兩項資產。設各資產對因子的斜率相同，但讓兩資產殘差時而同方向、時而相反。比較只留共同因子與保留完整殘差共變異的組合風險，核對兩者方差差額是不是來自殘差相依。再加一個不同時段，看看訓練期的正交性是否會自然延伸到新資料。

最後附估計期間和觀測數，註明用原始報酬還是超額報酬。至少提供一種替代因子或子期間，寫下斜率、剩餘風險和推論何處改變，以及有沒有共同資料錯誤。

## 圖解與練習

<figure class="risk-figure"><a href="assets/figures/04.svg"><img src="assets/figures/04.svg" alt="散點圍繞正斜率，垂直距離是模型殘差。" loading="lazy"></a><figcaption>訓練估計需真有因子變化，樣本外另檢查係數穩定。</figcaption></figure>

指出同一因子值仍有不同資產報酬的原因。 兩個殘差相互正相關時，假設殘差矩陣為對角會怎樣？

<details><summary>展開解析</summary>

對同向部位可能低估共同殘差風險。檢查樣本外和壓力期共變異。

</details>

## 原始來源

[Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)。因子、頻率與資料版本的官方研究資料範例。案例使用原創合成因子。

接著讀 [異質變異、自相關與 HAC 標準誤](#012-hac)。係數與推論使用各自的可靠性檢查。
