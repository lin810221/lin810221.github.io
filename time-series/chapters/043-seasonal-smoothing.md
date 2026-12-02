# Holt–Winters的加法與乘法季節

季節狀態和水準共同更新，仍需足夠循環與適合的資料尺度。

## 加法季節的基本表示
令週期$m$、水準$\ell_t$、趨勢$b_t$、季節$s_t$。一種傳統係數表示為
$$
\ell_t=\alpha(y_t-s_{t-m})+(1-\alpha)(\ell_{t-1}+b_{t-1}),
$$
$$
b_t=\beta^*(\ell_t-\ell_{t-1})+(1-\beta^*)b_{t-1},\quad
s_t=\gamma^*(y_t-\ell_t)+(1-\gamma^*)s_{t-m}.
$$
未來以最後水準、趨勢和對應季節相位組合。其他創新表示可用不同的$\gamma$，不能不換算便比較係數。
## 尺度與實際入口
乘法季節用比例而非固定差，通常需適當正值和數值範圍；零與負值不應為了讓模型能跑而無說明地平移。季節初始化需要足夠完整循環，還要處理缺格與日曆異常。
本課實際呼叫`ExponentialSmoothing`的加法趨勢、加法季節與估計初始化，檢查收斂並保存點預測。這個入口沒有提供完整ETS概率區間；若需分布，應使用相應創新模型與明確的預測方法，而非任意在平滑線旁加固定寬度。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener" aria-label="放大Holt-Winters實算加入趨勢與季節"><img src="assets/figures/33.svg" alt="專題使用訓練期估計加法趨勢和週期12季節成分。" loading="lazy"></a><figcaption>這個入口回傳點預測；不把任意Holt-Winters擬合直接冒稱完整ETS分布。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「Holt–Winters的加法與乘法季節」：核對原點以前的資料與該原點12步預測。再回答：把加法季節模型直接改成乘法，遇到零值時可以無條件忽略嗎？</p></div>

**練習：**把加法季節模型直接改成乘法，遇到零值時可以無條件忽略嗎？

<details><summary>展開解析</summary>

不能。乘法結構與正值、尺度有關，需重新定義資料處理與模型，不能只為避免錯誤而任意加常數。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py ets`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/exponential-smoothing.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
