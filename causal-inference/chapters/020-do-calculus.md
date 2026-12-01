# do-calculus與識別的邊界

圖上的三類合法轉換，可以把介入查詢連到觀察分布，但每一步都要檢查條件。

## 三種圖記號與轉換
令$I,B,W,Y$是互不重疊的變數集合。$G_{\bar I}$刪$I$入邊，$G_{\underline B}$刪$B$出邊。以下等式只在相應條件分布有支撐、以及宣告的因果圖與模型語意成立時使用。
規則一刪除觀察條件：若$(Y\perp B\mid I,W)_{G_{\bar I}}$，則
$$
p(y\mid\operatorname{do}(i),b,w)=p(y\mid\operatorname{do}(i),w).
$$
規則二交換介入與觀察：若$(Y\perp B\mid I,W)_{G_{\bar I,\underline B}}$，則
$$
p(y\mid\operatorname{do}(i),\operatorname{do}(b),w)=p(y\mid\operatorname{do}(i),b,w).
$$
## 刪除介入與實際用途
令$B(W)=B\setminus\operatorname{An}(W)_{G_{\bar I}}$，也就是在指定刪邊圖中，不是$W$祖先的那部分$B$。若$(Y\perp B\mid I,W)_{G_{\bar I,\overline{B(W)}}}$，規則三給出
$$
p(y\mid\operatorname{do}(i),\operatorname{do}(b),w)=p(y\mid\operatorname{do}(i),w).
$$
特殊的祖先限制防止任意刪掉會影響條件選擇的機制，不能省成「條件獨立就隨便拿掉do」。結合機率運算，這些規則可用於識別證明；本課可執行工具僅檢查小DAG的d-separation、傳統後門與二元前門算式，不宣稱實作一般識別演算法。
若某張圖下查詢未被觀察分布唯一決定，可以改問界限、補設計或取得介入資料。更多參數、更多訓練輪數不會讓原本不可識別的查詢突然有唯一答案。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener" aria-label="放大do介入切斷處置的原分派機制"><img src="assets/figures/15.svg" alt="宣告設定A之後，X到A的入邊被刪除，X到Y仍保留。" loading="lazy"></a><figcaption>介入改變生成機制；觀察A相同的人，通常仍保留原來的選擇機制。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「do-calculus與識別的邊界」：與後門檢查圖對照，解釋為何條件化和介入不是同一個操作。再用本節條件回答：沒有找到後門集合，是否已證明所有方法都無法識別？</p></div>

**練習：**沒有找到後門集合，是否已證明所有方法都無法識別？

<details><summary>展開解析</summary>

沒有。前門或其他do-calculus推導可能仍識別；反過來，某個套件給出估計數字也不表示查詢已被識別。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
