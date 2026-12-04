# 限額、停止規則與例外管理

風險數字要能連到有責任人的行動。

## 先理解這個問題

限額可以針對名目、Delta、Vega、損失、對手與資金，也可以同時存在。只設一個總VaR可能漏掉跳躍、集中、流動性與模型失效。超限後應有通知、凍結新增部位、減倉或例外核准流程，並留下時間與責任人。

## 定義、單位與條件

$$
\mathrm{Utilisation}_k=\frac{|R_k|}{L_k},\quad L_k>0
$$

$R_k$ 是第 $k$ 種已明定單位與期間的風險，$L_k$ 是其正限額；對單邊現金或損失限額應使用相應有向定義，不能把不同單位的使用率再任意相加。

## 手算與情境判讀

若Vega每百分點風險80、限額100，使用率80%；即使Delta為零，這項仍接近限額。可用現金缺口7屬另一個需要立即處置的條件，不能被低VaR抵銷。

## 使用邊界與檢查

政策需指定誰有權接受例外、有效多久、補充何種控制以及如何退出。課程提供可編輯模板，不替任何機構設定適當限額，更不將自動計算視為交易授權。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener"><img src="assets/figures/48.svg" alt="錯向風險與多重限額；機制示意，未估真實相關；名目、Greeks、對手與現金各有限額。" loading="lazy"></a><figcaption>機制示意，未估真實相關；名目、Greeks、對手與現金各有限額。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「錯向風險與多重限額」：沿箭頭說明信用與資金如何同時惡化。 再回答本單元問題：Delta零而Vega使用率120%，能說整體風險已合格嗎？</p></div>

**練習：**Delta零而Vega使用率120%，能說整體風險已合格嗎？

<details><summary>展開解析</summary>

不能。不同風險限額各自成立，Vega已超限，需依預定程序處置或由授權責任人核准例外。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
