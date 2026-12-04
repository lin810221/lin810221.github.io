# Carry與roll-down

持有收益、時間流逝與新市場變動要分清楚。

## 先定義情境

Carry常描述在指定利率、信用和融資假設下的收入及成本；roll-down描述時間經過、剩餘期限移動後，在所假設曲線上的價格變化。不同機構定義可能不同，報告先列方法，不能把兩個名稱當通用保證收益。
## 滾動價格

固定現金在 $t_i>h$支付，持有 $h$年後仍存續的現金，若假設未來剩餘期限曲線為 $D_h(u)$：

$$P_h^{\mathrm{scenario}}=\sum_{t_i>h}CF_iD_h(t_i-h).$$

例如一年後仍有一年到期的100，在假定一年因子0.97下售價97；期間已收到的票息需另外加入，不可同時留在剩餘價格中。
## 曲線不變也有定義

「相同剩餘期限曲線」與「沿今日遠期發展」是不同假設，得到的carry或roll也不同。上斜曲線下縮短期限可能有價格助益，但若利率、信用及流動性不利移動，實際總報酬仍可為負。
## 與完整案例分工

BondBench只做時間零的瞬時曲線重估，沒有假裝過了一年，也沒有計持有carry、再投資或融資。這個單元提供持有期思路；報告不能把瞬時價格壓力結果和一整年收入直接混加而不處理時點。真實策略還須成本、資金及可用價格。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/14.svg" target="_blank" rel="noopener" aria-label="放大Carry與roll的時點"><img src="assets/figures/14.svg" alt="Carry與roll的時點。相同剩餘期限曲線與沿遠期演變是不同假設。" loading="lazy"></a><figcaption>相同剩餘期限曲線與沿遠期演變是不同假設。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「Carry與roll的時點」：說明瞬時壓力不能直接當一年總報酬。再回答本單元問題：瞬時曲線上移的價格損失，可直接稱一年持有總報酬嗎？</p></div>

**練習：**瞬時曲線上移的價格損失，可直接稱一年持有總報酬嗎？

<details><summary>展開解析</summary>

不能。沒有經過持有期間，也未計票息、再投資、融資和交易成本。

</details>

## 來源與使用邊界

[ECB：Euro Area Yield Curves](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/html/index.en.html)。官方零息、遠期及平價曲線資料；本課使用原創曲線，並未下載真實行情。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
