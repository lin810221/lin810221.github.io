# 計數、曝光與過度離散

非負整數和觀察曝光，需要和連續常態水準模型分開思考。

## Poisson與條件平均
若在指定條件下$Y_t$為Poisson，
$$
P(Y_t=k\mid\mathcal I)=e^{-\mu_t}\mu_t^k/k!,\qquad k=0,1,\ldots,
$$
其條件均值與變異皆為$\mu_t$。若曝光$w_t>0$，可設$\mu_t=w_t\exp(X_t^\top\beta)$，將曝光放進log均值的offset；不能把不同曝光下的相同計數當成相同強度。
## 更多變異與動態仍需模型
NB2常用$\operatorname{Var}(Y_t\mid\mathcal I)=\mu_t+\alpha\mu_t^2$，$\alpha\ge0$；這只說明一種過度離散關係，並不自動建好時間相依。零膨脹、hurdle與真正間歇需求也有不同的零生成機制。
常態區間若延伸到負值，不能只裁切後仍宣稱原名目覆蓋。應使用合適分布、連結與評分，再檢查曝光、缺失和季節。本課提供定義、解析例子與圖解，主專題未擬合完整動態Poisson或負二項系統，不能以GARCH或一般回歸替代其分布語意。

## NB2的明列機率模型
對$\mu>0,\alpha>0$，令$r=1/\alpha$，可用大小參數$r$寫為
$$
P(Y=k)=\frac{\Gamma(k+r)}{\Gamma(r)\Gamma(k+1)}
\left(\frac r{r+\mu}\right)^r
\left(\frac\mu{r+\mu}\right)^k,\qquad k=0,1,\ldots.
$$
其平均與變異為
$$
\mathbb E[Y]=\mu,\qquad\operatorname{Var}(Y)=\mu+\alpha\mu^2.
$$
Gamma函數延伸階乘，對$r>0$可定義
$$
\Gamma(r)=\int_0^\infty u^{r-1}e^{-u}\,du,\qquad\Gamma(k+1)=k!.
$$
例如$\mu=4,\alpha=0.5$，$r=2$，變異12，零機率為$1/9$；相同均值Poisson的變異4、零機率$e^{-4}$。$\mu=0$是集中於零的退化分布，$\alpha\to0$則連到Poisson極限。它描述過度離散，不自動代表零膨脹或時間動態已被正確處理。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/61.svg" target="_blank" rel="noopener" aria-label="放大計數模型需看曝光、零值與過度離散"><img src="assets/figures/61.svg" alt="Poisson條件均值等於條件變異；NB2允許更大的變異。" loading="lazy"></a><figcaption>解析計數尺度；本課未在專題擬合完整動態Poisson或負二項模型。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「計數、曝光與過度離散」：辨識平均率、曝光與計數方差，避免對零值直接取對數。再回答：兩段觀察都是10件，但曝光分別1與5小時，是否代表相同事件強度？</p></div>

**練習：**兩段觀察都是10件，但曝光分別1與5小時，是否代表相同事件強度？

<details><summary>展開解析</summary>

不是。率分別10與2件／小時；需保留曝光，模型和評估都不能只比較計數。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
