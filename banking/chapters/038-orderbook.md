# 委託簿、價差與市場深度

可成交價格依方向、數量與當時掛單決定。

## 先理解這個問題

買一賣一是不同方向可立即成交的報價，中間價方便描述，但未必能實際成交。當買單吃掉最便宜賣量後，需要往較高價成交；大額交易還可能影響其他人掛單。不能把最後成交價乘所有數量，就當成保證可以平倉的價金。

## 定義、單位與條件

$$
\mathrm{Mid}=\frac{P_{\mathrm{ask}}+P_{\mathrm{bid}}}{2},\quad \mathrm{Spread}=P_{\mathrm{ask}}-P_{\mathrm{bid}},\quad \overline P=\frac{\sum_ip_iq_i}{\sum_iq_i}
$$

買賣報價為同時點同商品，通常 $P_{\mathrm{ask}}\ge P_{\mathrm{bid}}>0$；最後一式只對已成交數量求加權平均，未成交量另列，不能用零價補滿。

## 手算與情境判讀

賣量10單位報100、20單位報101，買25會先花1000再花1515，平均100.6；若買40，只有30可成交、仍缺10。這是靜態掛單算例，沒有假設市場會自動補量。

## 使用邊界與檢查

互動與選讀程式保留部分成交及未成交，不模擬實際撮合優先權、隱藏單或價格衝擊。交易所規則、時段及市場狀態必須另查，不用教材委託簿下真實交易結論。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener"><img src="assets/figures/29.svg" alt="委託簿：吃完便宜量後要付更高價；靜態掛單、無費用與衝擊；未成交不以零價補量。" loading="lazy"></a><figcaption>靜態掛單、無費用與衝擊；未成交不以零價補量。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「委託簿：吃完便宜量後要付更高價」：買25與買40分別會發生什麼？ 再回答本單元問題：買40但只掛30量，能把平均價套滿40嗎？</p></div>

**練習：**買40但只掛30量，能把平均價套滿40嗎？

<details><summary>展開解析</summary>

不能。需分別報已成交30、未成交10與實際平均成交價；未成交部分沒有已確認付款。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py orderbook`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS CPMI-IOSCO：Principles for Financial Market Infrastructures](https://www.bis.org/committees/cpmi/pfmi/overview)。基礎原則於2012發布，查核日不改寫為2026新版；清算、結算最終性、流動性及交割對付分開。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
