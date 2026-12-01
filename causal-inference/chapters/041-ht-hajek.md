# 逆機率加權：HT與Hájek各用什麼分母

權重改變比較樣本的代表性；有限樣本是否歸一化會改變估計器。

## ATE的Horvitz–Thompson形式
在適當識別條件下，ATE可表示為
$$
\tau=\mathbb E\left[\frac{AY}{e(X)}-\frac{(1-A)Y}{1-e(X)}\right].
$$
以樣本平均估它得到HT。已知隨機分派機率時，它有相應設計無偏性；若使用估計機率，不能無條件宣稱有限樣本仍完全無偏。
## Hájek分別歸一化兩臂
另一個常用ATE估計為
$$
\hat\tau_H=
\frac{\sum_i A_iY_i/\hat e_i}{\sum_i A_i/\hat e_i}
-\frac{\sum_i(1-A_i)Y_i/(1-\hat e_i)}{\sum_i(1-A_i)/(1-\hat e_i)}.
$$
分母是各臂權重總和，不是原樣本數。它是比例估計，常能改善有限波動，但不因此保證完全無偏。兩者在合適條件下可有相同極限目標，有限資料卻不必一樣。
若結果含大截距且權重總和略失衡，HT可能更敏感；Hájek的歸一化也不能修復未測混淆或缺乏支撐。程式讓呼叫者明選形式，不默默替換。解讀結果前先核對目標、權重、分母、是否估計分數，以及權重和結果的共同極端值。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener" aria-label="放大HT以樣本數除，Hájek以各組權重總和除"><img src="assets/figures/31.svg" alt="同一組權重可產生不同有限樣本估計器；兩者不能在程式中不加說明互換。" loading="lazy"></a><figcaption>本課HT入口僅實作ATE；其他目標使用明列的Hájek規則，不假裝同一公式全通用。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「逆機率加權：HT與Hájek各用什麼分母」：指出每個分母，再說明兩估計器的極限目標和有限樣本性質。再用本節條件回答：HT與Hájek有限結果不同，是否代表程式一定錯？</p></div>

**練習：**HT與Hájek有限結果不同，是否代表程式一定錯？

<details><summary>展開解析</summary>

不一定。兩者使用不同分母；應核對明列的估計形式和極限目標，再判斷是否有實作錯誤。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py ipw`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://miguelhernan.org/whatifbook)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
