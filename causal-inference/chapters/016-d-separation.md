# d-separation、Markov性與不能自動定向的圖

圖上的阻斷規則可以計算，圖與現實資料的連結仍需要假設。

## 路徑開閉的完整規則
給定條件集合$Z$，一條路徑要開啟，所有非碰撞中間點都不得在$Z$內，每個碰撞點則需自身或至少一個後代在$Z$內。若$X$到$Y$所有路徑都關閉，稱兩者被$Z$ d-separate。
在分布對DAG滿足因果Markov等條件時，圖上的d-separation可推出相應條件獨立：
$$
X\perp_GY\mid Z\quad\Longrightarrow\quad X\perp Y\mid Z.
$$
反向一般還需faithfulness等額外條件，不能把觀察到的零相關或條件獨立直接當成唯一圖結構。參數抵消、測量誤差與有限檢定能力都可能造成誤判。
## 本課算法做了什麼
小型DAG工具先取查詢節點與條件集合的祖先圖，把同一子節點的父節點連起成moral graph，再去除條件節點，最後檢查無向連通。這與指定DAG的d-separation規則一致；會拒絕重疊或不合法的查詢集合。
鏈與叉可能具有相同條件獨立關係，卻有不同介入意義；僅靠觀察獨立性不一定能定向。因果發現方法需要說明是否假設無潛在混淆、獨立擾動、時間資訊或特定函數形式。圖算法回傳true或false，不等於它替你確認了這些前提。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/66.svg" target="_blank" rel="noopener" aria-label="放大統計等價的DAG不一定有相同介入預測"><img src="assets/figures/66.svg" alt="上方為A到B到C的鏈，下方為B同時指向A與C的叉；兩者可有相同條件獨立資訊。" loading="lazy"></a><figcaption>此為Markov等價概念比較；觀察條件獨立限制相同，不代表介入A會有相同結果。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「d-separation、Markov性與不能自動定向的圖」：指出只有觀察獨立關係時還缺哪類時間、背景或介入資訊。再用本節條件回答：兩張DAG有相同條件獨立限制，就代表介入效果也必相同嗎？</p></div>

**練習：**兩張DAG有相同條件獨立限制，就代表介入效果也必相同嗎？

<details><summary>展開解析</summary>

不代表。Markov等價圖可能方向不同，對主動設定變數有不同預測；需額外時間、背景、介入或結構資訊。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py dag`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
