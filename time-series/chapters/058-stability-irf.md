# VAR穩定性、IRF與正交化

脈衝反應的座標和識別限制，決定它能被解讀到哪一層。

## 穩定的矩陣條件
VAR1若伴隨適當創新條件，穩定性要求$A$的譜半徑小於1；高階VAR則檢查companion矩陣。對VAR1，降階創新反應為
$$
\Psi_0=I,\qquad\Psi_h=A^h.
$$
一般高階有相應遞迴。IRF的lag0身份矩陣，可用來核對程式索引與創新座標。
## 降階與結構衝擊不同
若創新共變異$\Sigma$非對角，降階創新彼此相關。Cholesky分解$PP^\top=\Sigma$可產生一種正交反應$\Psi_hP$，但依變數順序改變；不同結構限制可能得到不同衝擊解讀。
這些數學轉換不自動識別政策介入。專題只保存明列非正交降階IRF與穩定旗標，不把它說成已識別的結構效果。正式分析應交代變數順序、尺度、確定項、識別假設和區間方法；點反應曲線本身不足以支撐機制結論。

例如兩序列殘差同時受共同衝擊，先把哪一個變數排在Cholesky前面，會改變另一個被解讀為獨立衝擊的部分；這是限制選擇而非資料自動給出的答案。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/44.svg" target="_blank" rel="noopener" aria-label="放大降階IRF是指定創新座標下的動態反應"><img src="assets/figures/44.svg" alt="二維合成VAR的第一個創新對各序列的估計反應。" loading="lazy"></a><figcaption>未施加結構識別限制；正交衝擊還會依變數順序而改變。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「VAR穩定性、IRF與正交化」：指出lag0身份矩陣，並區分非正交與Cholesky正交。再回答：Cholesky正交IRF是否不受變數排序影響？</p></div>

**練習：**Cholesky正交IRF是否不受變數排序影響？

<details><summary>展開解析</summary>

一般會受影響。排序相當於一組額外限制，不能把正交化名稱當作結構因果已被識別。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py var`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/vector_ar.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
