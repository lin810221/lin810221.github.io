# 遠期、期貨、選擇權與交換的權利

義務對義務，和買方有選擇權，是不同結構。

## 先理解這個問題

遠期由雙方約定未來交換；期貨通常標準化並透過結算制度管理逐日損益；選擇權買方取得權利、賣方承擔相應義務；交換則依契約在多個日期交換現金流。場內與場外描述交易安排，歐式與美式描述可履約時點，不能拿其中一項推論其他全部條件。

## 定義、單位與條件

$$
X_T^{\mathrm{long\ forward}}=m(S_T-K),\qquad X_T^{\mathrm{long\ call}}=m\max(S_T-K,0)
$$

$S_T\ge0$ 為結算標的價格，$K\ge0$ 為約定價格，$m>0$ 為每口乘數；兩式只列到期付款，尚未扣權利金及費用，亦未折現。

## 手算與情境判讀

設結算價80、約定價100、乘數1，多頭遠期付款是負20；買權到期付款為0，但先前支付的權利金並不退還。兩者都可能看對上漲方向，卻有不同的下檔與資金需求。

## 使用邊界與檢查

閱讀契約時另核對現金或實物交割、最後交易日、結算價算法及自動履約。美國股票選擇權的制度不能直接套用臺指選擇權，商品名稱相近也不代表結算流程一致。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/02.svg" target="_blank" rel="noopener"><img src="assets/figures/02.svg" alt="同一方向，不同權利義務；原創條款：履約或交割價100，乘數1，未含權利金。" loading="lazy"></a><figcaption>原創條款：履約或交割價100，乘數1，未含權利金。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「同一方向，不同權利義務」：比較終價低於100時兩條線。 再回答本單元問題：買權不用行使，為何還可能虧損？</p></div>

**練習：**買權不用行使，為何還可能虧損？

<details><summary>展開解析</summary>

權利金已支付。到期付款為零只是未取得履約收益，淨損益仍包含權利金的資金成本。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py payoff`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
