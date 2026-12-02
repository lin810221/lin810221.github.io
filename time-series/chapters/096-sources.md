# 版本、來源、實測與後續練習

經典定義、當日正式軟體與未執行方法分開記錄，讓課程可被更新與核對。

## 當日正式基準
2026-12-02查核Python3.15.2、NumPy2.5.5、SciPy1.18.1、pandas3.1.2、statsmodels0.15.0、scikit-learn1.9.1與arch9.0.0，並在隔離環境實際執行。statsmodels開發文件已有後續版本內容，但PyPI正式版仍0.15.0，不把開發頁當已發布教材基準。
完整直接與轉接相依保存在`requirements-lock.txt`；鎖版代表本次已測組合，不表示每個轉接相依都是全球最新。下次升級需重新查核、執行與更新原稿，不能只改首頁版本文字。
## 方法來源與未執行範圍
主要方法核對Hyndman與Athanasopoulos的Forecasting: Principles and Practice、正式statsmodels、pandas、scikit-learn與arch文件；conformal和基礎模型另連原作者研究資料。經典公式不虛構2026新版，線上頁面修訂與原研究出版年分開。
82項測試包含64項標準函式庫與18項正式套件測試；29個CLI入口可獨立重算。未執行真實業務部署、深度或基礎模型訓練、完整MinT估計、ACI、所有計數或連續時間工具。這些範圍在課內教清定義、算例與條件，實作結果則只宣稱真正執行的部分。可從新種子、新驗證期間與不同步長開始擴充，保留原始證據。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/70.svg" target="_blank" rel="noopener" aria-label="放大ForecastBench固定三個驗證與四個測試原點"><img src="assets/figures/70.svg" alt="240期合成資料使用120、144、168長度驗證；192、204、216、228作測試。" loading="lazy"></a><figcaption>採擴增訓練歷史；最終測試評估包含每次新原點前已觀察的結果。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「版本、來源、實測與後續練習」：確認每個模型都在相同原點與12步長上比較。再回答：課程引用當日正式版後，下一次更新可否只改版本號而不重跑？</p></div>

**練習：**課程引用當日正式版後，下一次更新可否只改版本號而不重跑？

<details><summary>展開解析</summary>

不可以。需要核對API與相依、執行範例與回歸、更新數學和下載包，並保留實測與未執行範圍。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://www.python.org/downloads/release/python-3152/)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
