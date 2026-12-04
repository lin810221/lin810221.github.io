# 垂直價差、蝶式與領口

把每一腿加起來，再談最大損益。

## 先理解這個問題

相同到期、不同履約價的選擇權可組成垂直價差；三個履約價可組蝶式，標的加賣權與空頭買權則形成領口。名稱只提供結構提示，實際風險由各腿方向、口數、履約型態及成本決定。若各腿成交不同步，還有短暫裸露與指派風險。

## 定義、單位與條件

$$
X_T^{\mathrm{bull}}=(S_T-K_1)^+-(S_T-K_2)^+,\quad 0\le X_T^{\mathrm{bull}}\le K_2-K_1,\quad K_1<K_2
$$

$x^+=\max(x,0)$；兩腿是同標的、同到期歐式買權，每腿一單位。今日淨支出 $D=C(K_1)-C(K_2)$，到期淨損益須再扣 $De^{rT}$，界限只是付款上界。

## 手算與情境判讀

買入履約100買權、賣出履約110買權，若淨付4且忽略利息，終價120付款10、淨賺6；終價90付款0、淨損4。蝶式為相同間距的一買、兩賣、一買，其峰值在中間履約價。

## 使用邊界與檢查

零成本領口只是初始權利金可能互抵，仍放棄上檔並存在交易、基差及信用成本。本課互動計算歐式到期結構，不模擬美式指派、券商跨腿保證金或所有複合策略。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener"><img src="assets/figures/15.svg" alt="垂直價差與跨式的付款輪廓；同到期歐式、每腿一單位；淨利還需扣權利金與資金成本。" loading="lazy"></a><figcaption>同到期歐式、每腿一單位；淨利還需扣權利金與資金成本。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「垂直價差與跨式的付款輪廓」：先列各腿，再辨識上界與折點。 再回答本單元問題：垂直價差付款上限10，是否代表淨利上限10？</p></div>

**練習：**垂直價差付款上限10，是否代表淨利上限10？

<details><summary>展開解析</summary>

不是。還要扣掉淨權利金、資金及交易成本；淨付4而不計其他成本時，最大淨利為6。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py spread`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
