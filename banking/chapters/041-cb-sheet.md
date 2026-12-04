# 中央銀行的資產負債表

準備金與通貨在央行是負債，不是資產。

## 先理解這個問題

央行資產可含對銀行債權、證券與外匯資產，負債可含準備金、通貨及政府等帳戶。銀行把準備金列資產，是因央行對銀行負有該項帳戶義務；視角交換後位置相反。央行具有特殊貨幣發行與政策職能，不能完全比照普通企業判斷。

## 定義、單位與條件

$$
A_{\mathrm{CB}}=R+C+L_{\mathrm{other}}+E_{\mathrm{CB}}
$$

$R$ 為銀行準備金負債，$C$ 為通貨，$L_{\mathrm{other}}$ 為其他負債，$E$ 為央行權益。BankBench省略其他負債與央行權益變動，初始其他資產230對應準備金180和通貨50。

## 手算與情境判讀

央行貸銀行20，資產增加對銀行債權20，負債增加準備金20；公眾提款20則負債內部從準備金轉通貨，央行總資產不必因此改變。

## 使用邊界與檢查

央行財務損益、政策能力與財政關係不能由單一會計權益數字下結論。案例沒有政府存款、外匯或完整央行收益，僅用於交易對手和貨幣負債的精確核對。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener"><img src="assets/figures/31.svg" alt="央行初始表：資產支持兩種貨幣負債；原創簡化，不含政府存款、外匯與完整央行損益。" loading="lazy"></a><figcaption>原創簡化，不含政府存款、外匯與完整央行損益。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「央行初始表：資產支持兩種貨幣負債」：把準備金180與通貨50加總。 再回答本單元問題：銀行準備金為何在央行表列負債？</p></div>

**練習：**銀行準備金為何在央行表列負債？

<details><summary>展開解析</summary>

因銀行持有對央行的帳戶請求權，央行是該貨幣性負債發行者；同一項在銀行是資產。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py balance`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Federal Reserve：Interest on Reserve Balances FAQ](https://www.federalreserve.gov/monetarypolicy/iorb-faqs.htm)。查核美國充裕準備金下的管理利率框架；制度例子不是臺灣操作規則，也未引用當日政策利率。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
