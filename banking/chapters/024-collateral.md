# 合格擔保、折減與可再動用資產

帳面證券不能同時拿去出售又全部抵押。

## 先理解這個問題

融資方通常只接受特定資產，並以折減後價值計算可借額。已設定擔保的資產可能受使用限制，不能在模型另一個步驟又當作完整可出售庫存。壓力時市值下跌與折減提高，會共同減少可融資金額。

## 定義、單位與條件

$$
F_{\max}=V_{\mathrm{unencumbered}}(1-h),\quad V_{\mathrm{pledged}}=F/(1-h),\quad 0\le h<1
$$

$V$ 是符合條件且未被占用的相容價值，$F$ 為借款，$h$ 為折減。本課用帳面單位乘固定折減的示範，不包含真實合格清單、波動追加或其他集中限制。

## 手算與情境判讀

可用證券100、折減10%，最多借90；要借45需占用50證券。借款償還一半，案例按相同比例釋放擔保，但真實協議可能有不同替換與釋回規則。

## 使用邊界與檢查

案例每筆檢查已抵押數量不超過持有證券，出售與央行資產交換只用未占用部分。資產可抵押也不代表授信已核准，更不能把未確認融資直接填入已可支付現金。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener"><img src="assets/figures/18.svg" alt="央行借20：多準備金，也多借款；兩側資產負債成對增加；10%折減需占用約22.222證券，不可重複出售。" loading="lazy"></a><figcaption>兩側資產負債成對增加；10%折減需占用約22.222證券，不可重複出售。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「央行借20：多準備金，也多借款」：確認權益不增加，並另核對擔保占用。 再回答本單元問題：借45、折減10%，能只占用45證券嗎？</p></div>

**練習：**借45、折減10%，能只占用45證券嗎？

<details><summary>展開解析</summary>

不能，簡式需要50；折減使融資額低於擔保價值，且這50不能再重複當未占用資產。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py cb-loan`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Federal Reserve：Ample Reserves Regime Basics](https://www.federalreserve.gov/econres/notes/feds-notes/implementing-monetary-policy-in-an-ample-reserves-regime-the-basics-note-1-of-3-20200701.html)。2020正式研究筆記供操作機制說明，非宣稱當年最新政策聲明；稀缺準備金與充裕準備金分開介紹。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
