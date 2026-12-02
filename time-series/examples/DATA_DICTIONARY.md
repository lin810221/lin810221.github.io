# ForecastBench資料字典

全部資料為原創合成與解析模型。序列t為0至239的月索引，沒有真實日曆觀測。

| CSV | 列數 | 用途與欄位 |
| --- | ---: | --- |
| series | 240 | t、value與oracle trend／season／calendar／noise／break_component。只有value與可計算日曆可入預測。 |
| predictions | 924 | phase、origin、target、horizon、method、actual、predicted、error、lower90、upper90。誤差actual減predicted；無區間用空欄。 |
| fold_scores | 77 | 每方法每折MAE、RMSE、bias、MASE、RMSSE與可用的區間評分、訓練AIC。不同模型IC不可任意比較。 |
| validation_ranking | 11 | 三折RMSE算術平均；不讀test。 |
| by_horizon | 132 | 11方法各12步，每點有4個測試原點。 |
| decomposition | 192 | 只對前192點作STL描述；不是每個歷史原點已知狀態。 |
| kalman | 60 | 局部水準先驗、創新、增益與過濾值／變異；15、16缺失。 |
| periodogram | 61 | 120點週期12正弦的非負頻率半譜，保持雙側功率慣例，非一般單側PSD。 |
| volatility | 12 | 正式arch對合成零均值GARCH估參後的解析變異預測。 |
| vintages | 40 | 前20事件初版於t加1，修訂於t加4；依release篩當時可用版本。 |

summary包含Python與套件、DGP、原點、選模規則、VAR／VECM、GARCH參數、檢定警告與來源雜湊；manifest不含自己，雜湊其餘11個原始輸出。

訓練區間採左閉右開；origin等於train_end_exclusive減1，target等於origin加horizon。新原點可納入先前已揭露值，但不能使用該原點未來標籤。MASE與RMSSE分母使用各折訓練的12期差分；空區間欄不是零寬度。
