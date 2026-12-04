# 錯向風險與壓力相關

最需要對手付款時，對手也可能最脆弱。

## 先理解這個問題

錯向風險指信用曝險增加時，交易對手信用狀況同時惡化。典型情境是以同一對手自身或高度相關資產作擔保，或商品企業在價格劇變時既出現負面營運衝擊又需支付衍生損益。平常小相關不保證壓力時仍小。

## 定義、單位與條件

$$
\mathbb E[E\,\mathbf1_D]=\mathbb E[E]\Pr(D)+\operatorname{Cov}(E,\mathbf1_D)
$$

$E\ge0$ 是相容違約時點曝險，$D$ 是違約事件。若共變異正，獨立乘積會漏掉額外聯動；式子是機率恆等分解，不代表已識別某個真實交易的相關大小。

## 手算與情境判讀

假設平均曝險10、違約機率2%，獨立乘積0.2；若共變異另有0.1，期望聯合曝險變0.3，未乘LGD前已增加一半。這只是機制算例，不是實際CVA估計。

## 使用邊界與檢查

簡化CVA函數明示獨立假設，所以不包含這一項。應用壓力情境與對手集中限額補充，不能在沒有資料與模型時宣稱已完整計量錯向風險。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener"><img src="assets/figures/48.svg" alt="錯向風險與多重限額；機制示意，未估真實相關；名目、Greeks、對手與現金各有限額。" loading="lazy"></a><figcaption>機制示意，未估真實相關；名目、Greeks、對手與現金各有限額。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「錯向風險與多重限額」：沿箭頭說明信用與資金如何同時惡化。 再回答本單元問題：為何獨立CVA可能低估錯向風險？</p></div>

**練習：**為何獨立CVA可能低估錯向風險？

<details><summary>展開解析</summary>

它把曝險與違約分開相乘，忽略兩者同時惡化的正聯動；需要相容聯合模型或壓力分析。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py cva`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
