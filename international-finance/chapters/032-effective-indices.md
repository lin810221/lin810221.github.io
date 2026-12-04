# 名目與實質有效匯率

多個貿易對手需要權重與統一方向。

## 先理解這個問題

單一美元報價無法代表一國對所有夥伴的貨幣變化。有效匯率將多幣報價依權重彙整；幾何平均自然對應比例變動。本節定義本幣強度指數，上升為升值，以便與BIS發布方向一致，但簡化權重不是BIS完整方法重建。

## 定義、單位與條件

$$
NEER_t=100\exp\!\left[-\sum_iw_i\ln\frac{S_{i,t}}{S_{i,0}}\right],\quad REER_t=NEER_t\frac{P_{D,t}/P_{D,0}}{\exp[\sum_iw_i\ln(P_{i,t}/P_{i,0})]}
$$

$w_i\ge0$ 且總和為一，所有報價和價格比正；$S_i$ 為本幣／第 $i$ 外幣。基期均為一百，兩指數上升表示本幣名目或實質升值。這是固定權重的教學籃子，未實作雙重貿易權重與動態更新。

## 手算與情境判讀

兩幣報價都增加 $10\%$，價格不變，不論合法權重如何，本幣強度NEER變成約 $90.9091$。若本國價格相對貿易對手再高 $10\%$，此例REER回到 $100$。

## 使用邊界與檢查

官方資料須查基期、涵蓋經濟體、權重與修訂。指數基期不同時不可直接比水平判定誰高估；本幣實質升值也不是政策好壞的單一評分。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener"><img src="assets/figures/24.svg" alt="雙邊實質與有效指數方向相反；雙邊單一幣對與多邊權重不同，不能只比較指數上升兩個字。" loading="lazy"></a><figcaption>雙邊單一幣對與多邊權重不同，不能只比較指數上升兩個字。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「雙邊實質與有效指數方向相反」：用同一10%名目貶值核對兩種定義。 再回答本單元問題：本國通膨比夥伴高、名目匯率不變，這裡REER怎麼動？</p></div>

**練習：**本國通膨比夥伴高、名目匯率不變，這裡REER怎麼動？

<details><summary>展開解析</summary>

在其他條件相同下上升，表示本國商品相對變貴、此定義下本幣實質升值。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py effective`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS Data Portal：Effective exchange rates](https://data.bis.org/topics/EER)。官方NEER與REER指數增加表示本幣升值；課內雙邊實質貶值指數方向相反，明確分開。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
