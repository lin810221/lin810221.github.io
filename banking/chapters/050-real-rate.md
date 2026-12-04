# 名目利率、預期通膨與實質利率

事前決策和事後購買力不同。

## 先理解這個問題

名目利率決定貨幣收付，實質利率則用物價變化調整購買力。事前用預期通膨衡量當時誘因，事後用實現通膨衡量實際購買力；不能拿事後已知物價代替當初預期，再說投資人早就知道結果。

## 定義、單位與條件

$$
1+r_{\mathrm{real}}=\frac{1+i}{1+\pi^e},\qquad r_{\mathrm{real}}\approx i-\pi^e
$$

$i,\pi^e>-1$ 且同期間，前式為確定性或預期通膨情境下的換算，後式是小幅度近似。隨機通膨下，期望比值與比值期望一般不相同，不能把簡式當完整資產定價。

## 手算與情境判讀

名目4%、預期通膨3%，精確情境實質率約0.970874%，近似1%。名目不變但預期通膨下降，實質條件可能反而更緊。

## 使用邊界與檢查

正式資料要記預期來源與期限，市場通膨補償還可能包含風險與流動性溢酬。固定收益課有通膨連結工具，本課重點是政策與借貸誘因的口徑。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/38.svg" target="_blank" rel="noopener"><img src="assets/figures/38.svg" alt="名目率不變，預期通膨改變實質條件；名目4%，同期間；隨機物價的期望比值另需模型。" loading="lazy"></a><figcaption>名目4%，同期間；隨機物價的期望比值另需模型。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「名目率不變，預期通膨改變實質條件」：比較精確換算和小幅度近似。 再回答本單元問題：名目利率不變，預期通膨下降會怎樣？</p></div>

**練習：**名目利率不變，預期通膨下降會怎樣？

<details><summary>展開解析</summary>

在其他相同的簡化情境中，實質利率提高；所以不能只看名目利率判斷融資條件鬆緊。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py real-rate`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[ECB：Transmission Mechanism of Monetary Policy](https://www.ecb.europa.eu/mopo/intro/transmission/html/index.en.html)。正式傳導機制資料；政策到物價有長短不一且不確定的時滯，不用單一相關證明因果。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
