# 時間序列中英名詞

## 時間序列 · Time series

按明定時間座標排列且可能相依的觀測。

## 隨機過程 · Stochastic process

指定各時刻聯合分布的隨機變數族。

## 樣本路徑 · Sample path

隨機過程的一次實現。

## 預測原點 · Forecast origin

界定當時可用資訊的出發時刻。

## 目標時刻 · Target time

預測要對應的未來時刻。

## 預測步長 · Forecast horizon

從原點到目標的時間或明列索引距離。

## 資訊集 · Information set

原點當時實際可得的資訊。

## 已知未來 · Known future covariate

當時就可提前取得的未來設計值。

## 發布時間 · Release time

資料版本首次可取得時刻。

## 事件時間 · Event time

結果所屬事件或時段的時間。

## 入庫時間 · Ingestion time

資料實際進入系統的時刻。

## 資料版本 · Vintage

同一事件在不同發布或修訂時刻的值。

## 當時版本合併 · As-of join

僅合併原點以前可取得的版本。

## 資料洩漏 · Data leakage

流程使用預測當時不可取得的資訊。

## 修訂 · Revision

對既有事件資料作新版本更新。

## 時間索引 · Time index

明定每個觀察所屬時點或時段。

## 規則頻率 · Regular frequency

依指定時間格排列的觀測頻率。

## 時段索引 · Period index

將觀察定義在日、月等時段。

## 時間戳 · Timestamp

表示特定時點的值。

## 曝光 · Exposure

事件量的時間、人數或其他觀察機會分母。

## 總量 · Flow total

對明列時段累積的量。

## 存量 · Stock level

某時點的狀態量，不任意跨期相加。

## 重採樣 · Resampling

依新時間格重新彙總或取樣。

## 缺格 · Missing time slot

預期時間格沒有觀測。

## 插補 · Imputation

以明列方法估計缺失值。

## 前向填補 · Forward fill

只依較早可得值填補後續缺失。

## 雙向平滑 · Two-sided smoothing

使用時點兩側資料的估計。

## 時區 · Time zone

將唯一時點映射為當地日曆的規則。

## 夏令時 · Daylight saving time

部分日曆會使本地時刻重複或不存在的調整。

## UTC · Coordinated Universal Time

常用的唯一時點儲存座標。

## 趨勢 · Trend

較慢的水準或方向性變化。

## 季節性 · Seasonality

與指定相位或日曆重複的結構。

## 循環 · Cycle

未必有固定長度的波動。

## 相位 · Phase

序列在指定週期內的位置。

## 加法分解 · Additive decomposition

以趨勢、季節與餘項相加表示。

## 乘法分解 · Multiplicative decomposition

以成分相乘表示，需核對正值與尺度。

## 季節調整 · Seasonal adjustment

按明列方法移除估計季節成分。

## 餘項 · Remainder

分解後未由其他成分描述的部分。

## STL · Seasonal-trend decomposition using LOESS

以局部平滑描述趨勢與季節。

## 局部迴歸 · LOESS

在附近資料擬合平滑關係的方法。

## 對數轉換 · Log transformation

將正值映射到對數尺度。

## Box–Cox · Box–Cox transformation

含對數極限的正值冪次轉換族。

## 回轉 · Back transformation

將變換尺度結果映射回原尺度。

## 偏差修正 · Bias adjustment

在明列分布條件下修正非線性回轉目標。

## 均值 · Conditional mean

指定資訊下的平均，平方損失的理想目標。

## 中位數 · Conditional median

指定分布的中間分位，絕對損失的理想目標。

## 差分 · Differencing

目前值減指定lag值的運算。

## 季節差分 · Seasonal differencing

目前值減上一個同相位週期值。

## lag運算 · Backshift operator

將序列往前期移動的算子。

## 過度差分 · Overdifferencing

不必要差分製造額外相依或邊界結構。

## 整合階數 · Integration order

取得相應平穩表示所需的差分階數。

## 弱平穩 · Weak stationarity

均值固定且共變異只依時間差，具有有限二階矩。

## 嚴格平穩 · Strict stationarity

有限維聯合分布在共同平移後相同。

## 遍歷 · Ergodicity

允許適當時間平均連到分布平均的額外性質。

## 混合 · Mixing

一類描述遠距相依衰減的條件。

## 白噪音 · White noise

本課弱定義為零均值固定變異且非零lag不相關。

## 獨立同分布 · IID

各觀察相互獨立且邊際分布相同。

## 創新 · Innovation

相應資訊下的新、未預見成分。

## 自共變異 · Autocovariance

不同lag的線性共同變動。

## 長期變異 · Long-run variance

涵蓋跨lag共變異的漸近平均尺度。

## 單位根 · Unit root

動態多項式根位於單位圓邊界的結構。

## ADF · Augmented Dickey–Fuller

以單位根為虛無的增廣檢定。

## KPSS · KPSS test

以指定水準或趨勢平穩為虛無的檢定。

## 確定項 · Deterministic term

常數、趨勢等非隨機設計項。

## ACF · Autocorrelation function

各lag的標準化線性相依。

## PACF · Partial autocorrelation function

控制中間lag後的線性投影關係。

## Yule–Walker · Yule–Walker equations

以自共變異連結AR係數的方程。

## Durbin–Levinson · Durbin–Levinson recursion

以lag遞迴求線性投影係數。

## Ljung–Box · Ljung–Box statistic

聯合檢查多lag自相關的統計量。

## 殘差 · Residual

擬合值與觀察值之差，需明列資訊範圍。

## 標準化創新 · Standardized innovation

以相應條件標準差縮放的創新。

## 基準 · Baseline forecast

規格透明、可重現的比較方法。

## 平均法 · Mean method

以訓練平均預測未來。

## 最後值法 · Naive method

以最後可得觀測作未來點預測。

## 季節naive · Seasonal naive

重複最後完整季節的相位值。

## 漂移 · Drift method

以首末平均變化外推最後值。

## 偏差 · Mean error

本課實際減預測之平均，正值表示低估。

## MAE · Mean absolute error

絕對誤差平均。

## RMSE · Root mean squared error

平方誤差平均再開根號。

## MASE · Mean absolute scaled error

以訓練基準差分尺度標準化的MAE。

## RMSSE · Root mean squared scaled error

以訓練平方差分尺度標準化的RMSE。

## MAPE · Mean absolute percentage error

以實際值作分母，零與小值需特別注意。

## 分位數 · Quantile

累積分布指定機率位置。

## Pinball · Pinball loss

分位數預測的不對稱絕對損失。

## 區間分數 · Interval score

同時考慮寬度與漏覆蓋的適當分數。

## 覆蓋率 · Coverage

結果落在指定集合的機率或觀察比例，需區分兩者。

## 銳利度 · Sharpness

在校準前提下預測分布集中程度。

## 滾動原點 · Rolling origin

模擬不同歷史出發點的預測。

## 擴增視窗 · Expanding window

訓練歷史隨原點向前累積。

## 固定視窗 · Sliding window

只使用原點以前指定長度歷史。

## 留白間隔 · Gap

訓練與測試列之間明列排除距離。

## 巢狀驗證 · Nested validation

把調參程序放在外層評估之前的歷史內。

## 保留測試 · Holdout test

不參與原選模的未使用評估區段。

## Diebold–Mariano · DM comparison

比較損失差並需考慮相依和模型條件的方法。

## HAC · Heteroskedasticity and autocorrelation consistent

在適當條件下估計長期變異的方式。

## 時間回歸 · Time-series regression

用明列設計與誤差模型描述時間結果。

## 外生設計 · Exogenous design

模型中的外部設計，語意需依假設核對。

## 季節虛擬變數 · Seasonal dummy

表示特定週期相位的設計欄。

## Fourier項 · Fourier terms

以sin與cos描述不同季節頻率。

## 諧波 · Harmonic

基本頻率的整數倍成分。

## 共線性 · Collinearity

設計欄線性重複或接近重複。

## AR誤差 · Autoregressive errors

回歸均值之外的動態誤差結構。

## SES · Simple exponential smoothing

以新觀測與舊水準加權更新。

## Holt · Holt trend method

同時更新水準與趨勢的平滑方法。

## 阻尼 · Damping

讓長步長趨勢貢獻逐步減少。

## Holt–Winters · Holt–Winters method

加入季節狀態的指數平滑。

## ETS · Error trend seasonal

按創新誤差、趨勢和季節分類的狀態模型。

## AR · Autoregression

以過去結果描述目前條件均值。

## MA模型 · Moving average model

以當期與過去創新描述結果。

## ARMA · Autoregressive moving average

組合AR與MA多項式。

## ARIMA · Autoregressive integrated moving average

對差分後序列建立ARMA。

## SARIMA · Seasonal ARIMA

包含季節多項式與季節差分。

## 可逆性 · Invertibility

讓相應創新由過去觀察穩定表示的條件。

## 最小表示 · Minimal representation

移除共同因子後避免冗餘的模型。

## 似然 · Likelihood

指定資料模型下的參數相對支持。

## 收斂 · Convergence

數值最佳化達到明列停止條件，不等於模型正確。

## AIC · Akaike information criterion

擬合與參數複雜度取捨，需核對可比性。

## AICc · Corrected AIC

在相應條件下的小樣本修正。

## SARIMAX · SARIMAX state-space model

正式套件的季節ARIMA與回歸狀態空間表示。

## 狀態 · State

動態模型中的未直接觀測或便利表示。

## 觀測方程 · Observation equation

連結狀態與觀察結果。

## 轉移方程 · Transition equation

描述狀態如何隨時間演進。

## Kalman filter · Kalman filter

線性Gaussian等相應條件下的遞迴狀態估計。

## Kalman增益 · Kalman gain

依先驗與量測變異分配更新權重。

## 過濾 · Filtering

只使用到目前時刻的狀態估計。

## 平滑 · Smoothing

使用固定整段資料估計較早狀態。

## 局部水準 · Local level

水準以隨機變動演進的狀態模型。

## 局部線性趨勢 · Local linear trend

水準與斜率可各自隨機演進。

## Diffuse初始化 · Diffuse initialization

對某些未知初始狀態使用特殊不確定性處理。

## VAR · Vector autoregression

多序列共同lag模型。

## Companion矩陣 · Companion matrix

將高階動態改寫成一階向量形式。

## 譜半徑 · Spectral radius

矩陣特徵值的最大絕對值。

## IRF · Impulse response function

指定創新座標下的動態反應。

## 正交化 · Orthogonalization

將創新重新分解為不相關座標。

## Cholesky · Cholesky factorization

依排序取得一種三角共變異分解。

## Granger關係 · Granger predictive relation

指定資訊內的增量lag預測關係。

## 共整合 · Cointegration

整合序列有平穩線性組合。

## VECM · Vector error correction model

以長期組合與短期差分描述共同動態。

## 共整合秩 · Cointegration rank

獨立長期平穩組合的維度。

## 頻譜 · Spectrum

將相應波動分配到不同頻率的表示。

## Periodogram · Periodogram

有限資料DFT功率估計，需明列縮放。

## DFT · Discrete Fourier transform

離散資料的頻率座標轉換。

## Nyquist頻率 · Nyquist frequency

規則取樣的半取樣頻率界線。

## 混疊 · Aliasing

不同連續頻率可能產生相同離散樣本。

## 譜洩漏 · Spectral leakage

有限窗讓頻域功率散到其他頻格。

## 窗函數 · Window function

對觀察區段加權以控制頻域取捨。

## PSD · Power spectral density

需明列單位與單側雙側慣例的功率密度。

## ARCH · Autoregressive conditional heteroskedasticity

條件變異依過去平方創新改變。

## GARCH · Generalized ARCH

再以過去變異狀態延續波動。

## 波動叢聚 · Volatility clustering

大或小變動在時間上成串出現。

## 持續性 · Persistence

某個狀態或衝擊消退的速度。

## 標準化t · Standardized Student-t

調整到明列尺度，常為變異1的t創新。

## EGARCH · Exponential GARCH

在對數變異上描述可能非對稱的動態。

## lag特徵 · Lag feature

依原點向過去取得的輸入，索引慣例需明列。

## 尾隨視窗 · Trailing window

只包含目前及較早觀測的窗口。

## 遞迴預測 · Recursive forecasting

將前一步預測加回歷史以產生下一步。

## 直接預測 · Direct forecasting

對各步長直接學習對應標籤。

## 多輸出預測 · Multi-output forecasting

一次產生未來向量。

## 局部模型 · Local model

每個序列各自估計參數。

## 全域模型 · Global model

跨多序列共享參數。

## 基礎模型 · Foundation model

經大規模預訓練後適應多任務的模型。

## Zero-shot · Zero-shot forecasting

未對指定任務重新訓練的使用方式，仍需評估。

## 樣本路徑預測 · Forecast sample paths

保留跨時間或跨序列相依的可能未來實現。

## Bootstrap · Bootstrap

依明列抽樣或模型策略近似不確定性。

## 區塊重抽 · Block bootstrap

保留短段內時間順序的重抽。

## 交換性 · Exchangeability

聯合分布對觀察重排不變的性質。

## Split conformal · Split conformal

以獨立訓練與校準分數構造預測集合。

## 校準秩 · Calibration rank

包含有限樣本修正的次序統計位置。

## ACI · Adaptive conformal inference

線上調整校準目標的一類方法，本課未執行完整算法。

## 邊際覆蓋 · Marginal coverage

平均跨相關資料分布的覆蓋。

## 條件覆蓋 · Conditional coverage

對指定條件或狀態的覆蓋，通常更強。

## 同時覆蓋 · Simultaneous coverage

整段或多個目標共同落在預測集合的事件。

## 階層序列 · Hierarchical series

具有樹狀加總關係的多序列。

## 分組序列 · Grouped series

可有交叉分類加總的多序列。

## 加總矩陣 · Summing matrix

將底層映射到各聚合層級的線性結構。

## Bottom-up · Bottom-up

先預測底層再加總。

## Top-down · Top-down

先預測總量再依規則分配。

## 調和 · Reconciliation

讓基礎預測符合已知加總結構。

## MinT · Minimum trace reconciliation

用相應誤差共變異作線性調和的方法。

## 縮減估計 · Shrinkage estimation

在資料不足時對估計結構作規律化。

## 概率一致性 · Probabilistic coherence

聯合預測與加總結構相容的要求。

## Poisson · Poisson count model

條件均值等於變異的計數模型。

## NB2 · Negative binomial variance form

允許變異比均值更大的一種計數表示。

## Offset · Offset

係數固定的設計項，常用於曝光。

## 間歇需求 · Intermittent demand

非零事件間有多個零時段的需求。

## Croston · Croston method

分開平滑非零大小與間隔。

## SBA · Syntetos–Boylan approximation

對基本Croston率作近似修正。

## TSB · Teunter–Syntetos–Babai

每期更新需求發生率的方法。

## 不規則取樣 · Irregular sampling

觀察間隔不固定。

## OU模型 · Ornstein–Uhlenbeck model

連續時間均值回歸模型。

## 異常 · Anomaly

相對指定正常模型的偏離。

## 變點 · Change point

資料機制或模型參數改變的位置。

## CUSUM · Cumulative sum

累積同方向偏離的監測統計。

## 誤警 · False alarm

正常條件下被誤報的事件。

## 偵測延遲 · Detection delay

真正改變到警報之間的時間。

## 結構轉折 · Structural break

較持續的水準、趨勢或動態變化。

## 回退 · Fallback

主模型失敗時依預先規則使用替代。

## 模型封存 · Model artifact

連參數、轉換、狀態與schema一起保存的版本。

## 資料契約 · Data contract

欄位、時間、口徑和品質的明確規則。

## SHA-256 · SHA-256

核對檔案一致性的雜湊，不是模型有效性證明。

## ForecastBench · ForecastBench

本課固定原點、原創合成資料的預測整合專題。
