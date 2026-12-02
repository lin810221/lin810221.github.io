# Holt趨勢與阻尼外推

水準、趨勢和長期阻尼有各自角色，不能只把平滑線拉長。

## 阻尼趨勢的更新
令$0\le\alpha,\beta^*\le1$，$0<\phi\le1$，一種基本Holt表示為
$$
\ell_t=\alpha y_t+(1-\alpha)(\ell_{t-1}+\phi b_{t-1}),
$$
$$
b_t=\beta^*(\ell_t-\ell_{t-1})+(1-\beta^*)\phi b_{t-1},\quad
\hat y_{T+h\mid T}=\ell_T+b_T\sum_{j=1}^h\phi^j.
$$
這裡$\beta^*$是趨勢平滑係數，不必等於ETS創新形式中的同名參數。$\phi=1$回到線性外推；小於1時長步長新增趨勢逐漸減少。
## 阻尼的好處與限制
線性資料1、2、3、4用合適初始化且$\phi=1$可預測5、6、7；相同資料改阻尼，遠期會較平緩。阻尼可降低不合理無限趨勢，但不是自動預知轉折的機制。
初始水準、初始趨勢和估計範圍都會影響結果。正式選擇需在保留原點評估，並區分點預測與概率模型；核心入口只展示指定係數的遞迴，沒有以平滑參數的合法範圍代替所有ETS可容許性條件。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大阻尼Holt讓長期趨勢逐步減弱"><img src="assets/figures/32.svg" alt="相同初始資料，phi1線性持續，phi0.8逐步平緩。" loading="lazy"></a><figcaption>阻尼不是估計已知轉折；也不能無條件消除外推偏差。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「Holt趨勢與阻尼外推」：辨識水平更新、趨勢更新與外推阻尼各自功能。再回答：phi小於1為何使長期趨勢變平？</p></div>

**練習：**phi小於1為何使長期趨勢變平？

<details><summary>展開解析</summary>

未來趨勢貢獻按phi的冪次逐步縮小；但它只是模型假設，不保證能掌握未知結構轉折。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py holt`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/exponential-smoothing.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
