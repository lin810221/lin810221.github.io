# 清算、總額結算與淨額結算

較少結算資金不等於沒有信用或日內風險。

## 先理解這個問題

清算整理交易義務，結算才依規則完成最終資產移轉。即時總額系統逐筆處理，可能需要較多日內流動性；淨額系統把多筆義務相抵，降低某個批次的淨支付需求，但在最終結算前可能累積等待與對手風險。

## 定義、單位與條件

$$
n_i=\sum_jp_{ji}-\sum_jp_{ij},\quad \sum_i n_i=0,\quad N=\sum_i\max(-n_i,0)
$$

$p_{ij}\ge0$ 是本批次從 $i$ 付給 $j$ 的義務，$n_i$ 為淨收款，$N$ 為淨付款合計。這是多邊淨額需求，不是任意順序逐筆結算的最低日內資金證明。

## 手算與情境判讀

A付B100、B付C80、C付A60，總交易240，淨額A負40、B正20、C正20，最終淨付款40。若一方違約或支付順序受限，仍需規則、擔保與流動性安排。

## 使用邊界與檢查

結算最終性需由系統規則與法律確認，畫面顯示成功不自動涵蓋所有撤銷或清償問題。課程不模擬實際支付系統違約處理，互動只展示清算數學與時序差異。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener"><img src="assets/figures/15.svg" alt="提款與淨額結算：不同層次的守恆；無銀行庫存現金；批次淨額和實際逐筆時序是不同問題。" loading="lazy"></a><figcaption>無銀行庫存現金；批次淨額和實際逐筆時序是不同問題。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「提款與淨額結算：不同層次的守恆」：分開解釋貨幣形式轉換與批次淨額。 再回答本單元問題：淨付款40是否證明整天只要40資金就一定順利？</p></div>

**練習：**淨付款40是否證明整天只要40資金就一定順利？

<details><summary>展開解析</summary>

不證明。它是批次淨額結果，逐筆順序、日內限制與違約處理可能產生不同需求。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py settlement`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS CPMI-IOSCO：Principles for Financial Market Infrastructures](https://www.bis.org/committees/cpmi/pfmi/overview)。基礎原則於2012發布，查核日不改寫為2026新版；清算、結算最終性、流動性及交割對付分開。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
