# PACF：控制中間lag後的線性關係

PACF用來區分某些低階結構，但不會替任意資料自動辨認唯一模型。

## 從線性投影定義
對弱平穩、具有適當非奇異共變異的序列，把$Y_t$投影在前$k$個lag，最後一個係數可視為lag$k$的偏自相關。lag2在相應標準化下為
$$
\alpha_{22}=\frac{\rho(2)-\rho(1)^2}{1-\rho(1)^2}.
$$
當分母退化時，不能硬算有限係數。樣本估計可用Yule–Walker、OLS或Burg，方法與分母不同，有限樣本圖不必完全相同。
## 截尾是理論模型的特性
平穩AR1在lag1之後的理論PACF為零；一般AR的理論PACF在階數後截尾。MA模型則常是ACF截尾，PACF逐漸衰減。但有限樣本、季節、混合ARMA與轉折會模糊這些樣式。
本課核心以共同分母ACF做Durbin–Levinson遞迴，並與statsmodels的相同Yule–Walker慣例核對。不要把一張圖的某個超界尖峰，直接當作加入很多lag的充分理由；階數仍需限制複雜度與驗證過擬合。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener" aria-label="放大PACF控制中間lag，和ACF回答不同問題"><img src="assets/figures/17.svg" alt="AR1的理論PACF只有lag1非零，MA1的ACF只有lag1非零。" loading="lazy"></a><figcaption>MA符號依本課正號定義；軟體慣例需核對，不照圖名猜係數。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「PACF：控制中間lag後的線性關係」：比較兩種圖何處截尾，並保留模型與有限樣本的差別。再回答：兩個套件的PACF數值略有差異，首先應檢查什麼？</p></div>

**練習：**兩個套件的PACF數值略有差異，首先應檢查什麼？

<details><summary>展開解析</summary>

先核對Yule–Walker、OLS或Burg方法、分母調整、lag範圍與樣本處理，而不是直接判定其中一個錯誤。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py acf`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
