# PD、LGD、EAD 與期望損失

先統一持有期、違約定義與貨幣。

## 核心概念

信用損失取決於是否違約、違約時的暴險及回收。PD 是指定期間違約機率，LGD 是違約後損失比例，EAD 是違約時暴險。若回收會延遲，LGD 定義必須明示折現、回收費用和資料期。

## 定義與算例

$$
EL=PD\,\mathbb E[LGD\cdot EAD\mid\mathrm{default}],\qquad EL=PD\cdot LGD\cdot EAD\quad\text{（固定條件輸入）}
$$

$PD,LGD\in[0,1]$，$EAD\ge0$。在 EAD 固定且 LGD 為條件違約平均、採相同期間口徑時，可用乘積。例一年 $PD=2\%,LGD=40\%,EAD=1000$，模型 EL 為八。

## 判讀與限制

若提款與回收皆隨壓力改變，需估計違約條件下兩者乘積的期望。教材簡例可用於機制手算，正式會計或監理計量還有各自規則與資料要求。

## 操作與核對

將面板的違約率調成零，確認同一口徑下預期損失消失，但保留暴險金額。再以壓力情境同時改機率、回收率和借款人提款狀態，觀察乘積增加多少。用一般時點的平均 LGD 去估壓力組合前，先問只有哪些違約案例提供回收資料，以及觀察期是否完整。

附違約口徑、觀察期間、回收期間與暴險時點。另列單戶平均損失、產業集中、共同情境與分組校準。將缺少完整觀察的樣本標成待確認，保留其對結果的敏感度。

## 圖解與練習

<figure class="risk-figure"><a href="assets/figures/13.svg"><img src="assets/figures/13.svg" alt="以2%機率、40%損失率、1000暴險得到8的期望損失。" loading="lazy"></a><figcaption>固定條件輸入手算；共同違約影響組合尾端。</figcaption></figure>

辨認哪些輸入可隨經濟壓力共同變動。 報告 LGD 輸入四十還是零點四？

<details><summary>展開解析</summary>

本課用比例，因此輸入零點四，輸出貨幣損失。

</details>

## 原始來源

[BIS Basel Framework，信用風險 CRE](https://www.bis.org/committees/bcbs/basel-framework/standard/cre?allChapters=true&chapter=56)。核對監理預期損失與 PD、LGD、EAD 定義。正式監理判定需要其他規則。

接著讀 [信用機率校準與 Brier 分數](#038-credit-calibration)。區分排序能力和機率刻度。
