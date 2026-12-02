# Periodogram：DFT、縮放與頻率解析度

公式與單側慣例明確，才能讓實算功率與軟體圖形一致。

## 本課的DFT定義
去均值資料長度$n$，在$\nu_k=k/n$定義
$$
I(\nu_k)=\frac1n\left|\sum_{t=0}^{n-1}(y_t-\bar y)e^{-i2\pi kt/n}\right|^2.
$$
核心只輸出非負頻率半譜，保留雙側慣例的功率；若要整合回變異，內部正頻率通常需乘2，DC與偶數長度Nyquist端點不乘。不能和任意套件的單側PSD直接逐值相比。
## 解析度與估計不穩
120點、週期12的解析正弦，在$1/12$有明確峰；頻率格間隔$1/120$。補零可讓繪圖格更密，卻不新增真實觀測資訊或保證分開非常靠近的頻率。
原始periodogram的逐頻率變異不會只因樣本變長就自然消失；正式譜估計可能用平滑、Welch等方法，各有偏差與解析度取捨。專題只以明列DFT作機制核對，未把最高峰當作已做顯著性檢定或已校準季節發現。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大週期12的正弦在頻率1除以12形成峰值"><img src="assets/figures/46.svg" alt="本課DFT periodogram對120點解析正弦的實算功率。" loading="lazy"></a><figcaption>未作PSD平滑或峰值顯著性檢定；頻譜高峰也不保證未來季節固定。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「Periodogram：DFT、縮放與頻率解析度」：核對頻率以每樣本循環表示，再轉換成時間週期。再回答：把原序列補零，是否等於取得更多時間資料並提高真實頻率識別能力？</p></div>

**練習：**把原序列補零，是否等於取得更多時間資料並提高真實頻率識別能力？

<details><summary>展開解析</summary>

不是。它主要插值頻率格，未新增觀測，仍受原資料長度、窗與噪音限制。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py spectrum`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
