# 乘法SARIMA與季節交互lag

季節與非季節多項式相乘，會產生交互lag，並非任意加入兩組獨立係數。

## 完整季節表示
週期$m$下，一種SARIMA形式為
$$
\Phi_p(B)\Phi_P(B^m)(1-B)^d(1-B^m)^D Y_t
=c+\Theta_q(B)\Theta_Q(B^m)\varepsilon_t.
$$
大寫階數描述季節多項式，小寫描述非季節部分；$d,D$是差分，不能和AR、MA階數混為一談。根檢查針對差分後模型，不表示原水準已沒有整合單位根。
## 相乘的限制與資料需求
例如$(1-\phi B)(1-\Phi B^{12})$包含lag1、12和13，lag13係數由前兩者的乘積限制，不是第三個任意參數。這可用少量參數表示季節動態，也可能在資料不足或季節改變時失準。
專題以週期12的固定SARIMA候選做每折估計，未用最終測試挑階數。短月序列只有少數年度循環，季節差分和多個季節參數會很快消耗資訊；應檢查收斂、殘差、可逆邊界與原尺度回測，而不是看到12期尖峰就堆疊大量階數。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/38.svg" target="_blank" rel="noopener" aria-label="放大季節差分與一般差分消去的結構不同"><img src="assets/figures/38.svg" alt="每12期重複的季節，在lag12差分中抵消；線性趨勢留下常數。" loading="lazy"></a><figcaption>這是用於機制對照，兩條線的單位語意不同，不以高度判斷誤差。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「乘法SARIMA與季節交互lag」：解釋為何差分階數與季節階數分開命名。再回答：乘法季節AR1加非季節AR1，為何會出現lag13？</p></div>

**練習：**乘法季節AR1加非季節AR1，為何會出現lag13？

<details><summary>展開解析</summary>

兩個多項式相乘產生交互項，lag13的係數受原係數乘積限制，並非任意額外自由參數。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py sarima`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/arima.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
