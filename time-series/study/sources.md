# 來源、正式版本與查核日期

本次查核2026-12-02。公式與圖解為原創整理及模型算例，沒有複製書籍圖稿或長段文字；經典出版年不因查核日期變成新版。

- [Forecasting: Principles and Practice，Hyndman與Athanasopoulos](https://otexts.com/fpp3/)：線上第三版；配合作者章節的時間圖、分解、評估、平滑、ARIMA和調和。線上改版與原紙本出版不同。
- [Toolbox與rolling-origin](https://otexts.com/fpp3/toolbox.html)、[ARIMA](https://otexts.com/fpp3/arima.html)、[指數平滑](https://otexts.com/fpp3/exponential-smoothing.html)、[回歸](https://otexts.com/fpp3/regression.html)、[階層](https://otexts.com/fpp3/hierarchical-forecasting.html)：部分舊子頁現導到整章，教材使用當前章節網址。
- [statsmodels正式文件](https://www.statsmodels.org/stable/)與[PyPI正式0.15.0](https://pypi.org/project/statsmodels/0.15.0/)：正式頁與當日PyPI一致；開發頁含0.16內容，不當成已發布基準。
- [State-space forecasting](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html)、[ARIMA API](https://www.statsmodels.org/stable/generated/statsmodels.tsa.arima.model.ARIMA.html)、[STL](https://www.statsmodels.org/stable/generated/statsmodels.tsa.seasonal.STL.html)、[VAR／VECM](https://www.statsmodels.org/stable/vector_ar.html)。
- [pandas時間資料](https://pandas.pydata.org/docs/user_guide/timeseries.html)：頻率、時區、日曆與重採樣，實測3.1.2。
- [scikit-learn lag特徵與時間驗證](https://scikit-learn.org/stable/auto_examples/applications/plot_time_series_lagged_features.html)：實測1.9.1，自行撰寫原創合成案例，沒有沿用其資料或圖。
- [arch9正式預測文件](https://bashtage.github.io/arch/univariate/forecasting.html)：解析、模擬與bootstrap的適用範圍，以及variance與residual variance差別。
- [Croston 1972正式文章](https://doi.org/10.1057/jors.1972.50)、[Teunter等2011需求與淘汰](https://doi.org/10.1016/j.ejor.2011.05.018)：原始年份與當前查核分開，TSB介紹不冒稱已在專題執行。
- [Gibbs與Candès 2021，自適應conformal研究](https://arxiv.org/abs/2106.00170)：時序轉移下需分清基本交換性保證與其他線上長期覆蓋目標；本課未執行完整ACI。
- [TimesFM原始2024研究](https://research.google/pubs/a-decoder-only-foundation-model-for-time-series-forecasting/)、[作者TimesFM-3介紹](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)：原論文和後續模型不同；本課未執行模型下載、訓練或當日服務API。
- [Python3.15.2正式發布](https://www.python.org/downloads/release/python-3152/)。NumPy2.5.5、SciPy1.18.1、pandas3.1.2、scikit-learn1.9.1、arch9.0.0均從官方PyPI正式資料與文件交叉查核，另實際安裝執行。

套件是本課更新當日基準，不替其他舊課自動改版。讀者應保留本次鎖版以重現；升級時重新查核與驗證。
