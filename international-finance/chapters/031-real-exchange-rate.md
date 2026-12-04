# 雙邊實質匯率與基期指數

先確認指數上升代表實質升值還是貶值。

## 先理解這個問題

名目匯率與兩地價格同時變動，才決定相對購買力。為避免混用兩國CPI的任意水平，本課以各自相對基期的價格比建立雙邊實質指數。它的方向定為本幣實質貶值上升，與後面BIS有效匯率的本幣升值方向不同。

## 定義、單位與條件

$$
q_t=100\frac{S_t}{S_0}\frac{P_{F,t}/P_{F,0}}{P_{D,t}/P_{D,0}}
$$

所有價格與匯率為正，$S$ 是本幣／外幣，基期指數為 $100$。$q$ 上升表示外國商品相對本國商品更貴，亦即這個定義下本幣實質貶值。指數變化與絕對PPP偏離程度不是同一概念。

## 手算與情境判讀

名目報價由 $30$ 到 $33$，本國價格增 $5\%$、外國增 $2\%$，指數為 $100\times1.1\times1.02/1.05\approx106.857143$。名目貶值部分被本國較高通膨抵消。

## 使用邊界與檢查

比較其他教材時先看匯率與價格比方向。實質貶值不保證出口量立即增加，還有契約、進口投入、需求彈性與產能限制；指數也不直接等於競爭力或福利。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener"><img src="assets/figures/24.svg" alt="雙邊實質與有效指數方向相反；雙邊單一幣對與多邊權重不同，不能只比較指數上升兩個字。" loading="lazy"></a><figcaption>雙邊單一幣對與多邊權重不同，不能只比較指數上升兩個字。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「雙邊實質與有效指數方向相反」：用同一10%名目貶值核對兩種定義。 再回答本單元問題：此指數上升百分之十，是否能直接讀成BIS REER也上升百分之十？</p></div>

**練習：**此指數上升百分之十，是否能直接讀成BIS REER也上升百分之十？

<details><summary>展開解析</summary>

不行。本課雙邊實質指數上升定為本幣貶值，BIS REER上升定為本幣升值，且後者還有多邊權重。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py real`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[IMF：Real Exchange Rates, What Money Can Buy](https://www.imf.org/en/Publications/fandd/issues/Series/Back-to-Basics/real-exchange-rates)。基礎教材供購買力與實質匯率解讀；引用前先檢查其報價方向，不把PPP當短期預測或可成交價。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
