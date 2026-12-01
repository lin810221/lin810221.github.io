# 均值差、Neyman變異與影響分數區間

標準誤屬於特定估計器、設計與抽樣目標，不能任意跨情境借用。

## 均值差的常用估計
對兩組獨立單位，常用標準誤為
$$
\widehat{\operatorname{SE}}(\bar Y_1-\bar Y_0)
=\sqrt{\frac{s_1^2}{n_1}+\frac{s_0^2}{n_0}}.
$$
在完全隨機化有限母體中，精確隨機化變異還含不可觀察的個體效果變異扣項；省略後的Neyman估計具有相應保守解釋。在獨立超母體抽樣的常見框架，上式則有另一個變異論證。不能把兩種設計混稱完全相同。
## 常態近似與其他分數
大樣本常報$\hat\tau\pm z_{0.975}\widehat{\operatorname{SE}}$，其中$z_{0.975}\approx1.96$。小樣本、重尾、群集或弱工具可能需要不同方法，不能所有設計都以1.96處理。
若估計器可由合適的交叉擬合分數$\hat\psi_i$平均，常用
$$
\widehat{\operatorname{SE}}=\frac{s_{\hat\psi}}{\sqrt n},\qquad
\hat\tau=\frac1n\sum_i\hat\psi_i.
$$
這需要獨立單位、識別、正則性及nuisance收斂等條件，不是把任意模型的逐人輸出拿來算樣本變異就有效。AIPW章會說明影響函數與交叉擬合。
一條已得到的頻率學95%區間，不是參數有95%機率在其中；覆蓋率描述重複程序。區間也沒有自動包住未測混淆或錯誤外推，需把這些不確定性另外呈現。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大信賴區間的機率屬於重複程序"><img src="assets/figures/20.svg" alt="多條人工區間有的跨過固定真值、有的沒有，說明程序覆蓋與單次區間的差別。" loading="lazy"></a><figcaption>人工幾何示意，沒有估計覆蓋率；95%不是參數落在這一條頻率學區間的後驗機率。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「均值差、Neyman變異與影響分數區間」：指出固定的是哪個參數、變動的是哪個程序輸出。再用本節條件回答：把配對重用的資料當成獨立樣本套上均值差公式，會有何問題？</p></div>

**練習：**把配對重用的資料當成獨立樣本套上均值差公式，會有何問題？

<details><summary>展開解析</summary>

對照重用造成相依與額外估計結構，普通獨立兩組公式可能失真；需尊重匹配與設計的推論方法。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://miguelhernan.org/whatifbook)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
