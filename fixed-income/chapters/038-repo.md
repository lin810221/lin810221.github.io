# Repo與reverse repo

同一筆交易從借款人和出資人看，有不同名稱。

## 現金與擔保交換

借現金一方出售證券並約定日後買回，另一方暫時提供資金並取得擔保。方向需明說從誰的角度，repo和reverse repo不等於兩種互不相干工具。具體權利、違約及資產處分按主契約。
## 單利買回金額

借入現金 $L\geq0$，repo年率 $r$、天數 $d\geq0$、基準 $B$，簡化買回價金為：

$$Repayment=L\left(1+r\frac dB\right).$$

借95、年率4%、30天、365基礎，利息約0.3123，償付約95.3123。這不是債券票息，抵押證券期間付款如何處理也要按契約。
## 擔保仍有風險

擔保價值會波動，融資可能需續借或被要求補擔保；對手方、結算及法律權利也重要。特殊券和一般擔保資金的利率可能不同，SOFR是特定美元市場基準，不是每個人都能按同率借。
## 實作邊界

本課用固定期間、利率與給定haircut驗算現金，不模擬真實交易商額度、結算失敗或抵押品替換。把到期還款日放入資金表，不能只報票息減融資率的利差，就宣稱槓桿持債風險已受控。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener" aria-label="放大Haircut改變初始資金需求"><img src="assets/figures/29.svg" alt="Haircut改變初始資金需求。借款加自有資金等於100；實際融資仍需信用與契約。" loading="lazy"></a><figcaption>借款加自有資金等於100；實際融資仍需信用與契約。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「Haircut改變初始資金需求」：比較5%和20%haircut，說明不是損失上限。再回答本單元問題：借95、4%、30天、365基礎，repo利息約多少？</p></div>

**練習：**借95、4%、30天、365基礎，repo利息約多少？

<details><summary>展開解析</summary>

0.3123，買回約95.3123；實際其他費用及條款另核對。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py repo`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[Federal Reserve：Proportionate Margining for Repo](https://www.federalreserve.gov/econres/notes/feds-notes/proportionate-margining-for-repo-transactions-20250214.html)。官方研究說明融資、擔保與haircut機制；本課不採其樣本統計作市場預測。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
