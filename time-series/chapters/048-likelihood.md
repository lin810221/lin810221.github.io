# 創新似然、估參、收斂與資訊準則

軟體回傳結果不代表找到可靠最適解，也不代表所有AIC能直接比較。

## 常態創新的預測誤差表示
若模型的一步創新為$v_t$、變異$F_t>0$，適當初始化下的Gaussian log likelihood含
$$
\ell=-\frac12\sum_t\left[\log(2\pi)+\log F_t+v_t^2/F_t\right].
$$
差分、diffuse初始化、條件似然或缺失會影響實際項目，不能把這個概念式當作所有套件結果的逐位元重建。似然仍依誤差分布與模型條件。
## AIC與AICc的可比範圍
對最大化log likelihood為$\hat\ell$、估計參數數量$k$，
$$
AIC=-2\hat\ell+2k.
$$
$k$需依實際模型核對變異、確定項等估參，不能只數AR與MA階數。不同轉換、樣本、差分處理與似然常數可能破壞可比性。
## AICc的小樣本修正
在相應模型條件與樣本數$n>k+1$下，常見形式為
$$
AICc=AIC+\frac{2k(k+1)}{n-k-1}.
$$
例如$\hat\ell=-47,k=3,n=40$，AIC100，修正後約100.667；軟體對有效樣本與參數的計數需核對，不是對任意估計問題都可無條件套用。
要檢查收斂旗標、警告、參數邊界、根與殘差，而非只讀最小AIC。專題對state-space最佳化未收斂會明確失敗，不悄悄以該數字當成功預測；所有候選的保留誤差亦另外保存，資訊準則不取代樣本外驗收。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener" aria-label="放大AR平穩與MA可逆都要檢查相應多項式根"><img src="assets/figures/36.svg" alt="AR1 phi0.7的根1.4286在單位圓外；phi1根位於邊界。" loading="lazy"></a><figcaption>高階模型需檢查全部根；平穩和可逆分屬不同多項式。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「創新似然、估參、收斂與資訊準則」：先寫多項式再求根，不把係數與根顛倒。再回答：兩模型在不同轉換尺度或不同有效樣本上算出的AIC，可否無條件選較小者？</p></div>

**練習：**兩模型在不同轉換尺度或不同有效樣本上算出的AIC，可否無條件選較小者？

<details><summary>展開解析</summary>

不能。需先確認相同資料、尺度、似然定義與可比條件；仍應用一致保留預測檢查任務表現。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/generated/statsmodels.tsa.arima.model.ARIMA.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
