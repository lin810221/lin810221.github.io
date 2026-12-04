# 保證金現金階梯與資金缺口

把要求、支付與未支付逐時列清楚。

## 先理解這個問題

流動性管理應沿時間排列可用資金、交付時點、追繳和已確認融資。帳面互抵的部位可能有不同清算管道，不能先假設所有流入都可立刻支付所有流出。預先設想「不夠時怎麼辦」比事後用無限借款讓模型繼續跑更有用。

## 定義、單位與條件

$$
A_i^{\mathrm{paid}}=\min(A_i^{\mathrm{requested}},\max(C_i,0)),\quad U_i=A_i^{\mathrm{requested}}-A_i^{\mathrm{paid}}
$$

$A\ge0$ 是同時點補款，$C_i$ 是已可動用現金，$U_i\ge0$ 是未滿足額。本示範不允許新借款，未滿足即按觀察價格平倉，釋回剩餘保證金並保留負現金應付缺口。

## 手算與情境判讀

要求補12、手邊5，實付5、未滿足7；不能把12全部從帳上扣掉再聲稱已完成追繳。平倉後如果保證金負值，釋回也可能使現金為負，這個應付缺口不能歸零藏掉。

## 使用邊界與檢查

實際券商可能採不同時限與處置，本課規則全為假設。平倉示範忽略價格衝擊與費用，並不保證立即成交或沒有後續債務；整合避險帳簿則另採明示理想融資，不能混為一個系統。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener"><img src="assets/figures/47.svg" alt="要求、實付與未付必須分欄；可用5、要求12；示範規則不足即平倉，不代表實際券商通用規則。" loading="lazy"></a><figcaption>可用5、要求12；示範規則不足即平倉，不代表實際券商通用規則。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「要求、實付與未付必須分欄」：不要把未滿足7藏到自動借款。 再回答本單元問題：要求12、有5，程式應保留哪些欄位？</p></div>

**練習：**要求12、有5，程式應保留哪些欄位？

<details><summary>展開解析</summary>

至少要求12、實付5、未付7及後續處置；若平倉後仍有負現金，要保留應付缺口。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py cash`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[CME：Margin, Know What Is Needed](https://www.cmegroup.com/education/courses/introduction-to-futures/margin-know-what-is-needed)。官方交易教育核對初始、維持與補款概念；教材保證金全為假設，實際規則、時點及券商加收另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
