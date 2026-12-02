# 時間序列小型核心與ForecastBench

實測Python3.15.2，正式版本查核2026-12-02。20個標準函式庫入口不需安裝其他套件；9個科學套件入口與整合專題需完整安裝鎖版相依。無模型下載、API、GPU或外部服務。

```bash
python --version
python run_models.py --list
python run_models.py ar1
python -m unittest discover -s . -p test_core.py -v
python -m pip install -r requirements-lock.txt
python -m unittest discover -s . -p 'test_*.py' -v
python run_models.py sarima
python forecastbench.py --output reports/my-run
```

輸出路徑必須不存在，程式拒絕覆寫舊結果。核心64項測試，正式套件18項，共82項。`requirements.txt`記錄當日最新正式主要套件，lock另保存實測轉接相依組合；不將開發文件中的後續版本當成已發布版本。

標準入口：difference、acf、baselines、metrics、scores、backtest、ses、holt、ar1、simulation、kalman、spectrum、garch、features、blocks、conformal、hierarchy、intermittent、cusum、vintages。套件入口：stl、arima、sarima、dynamic、ets、ml、var、volatility、stationarity。

`lag_rows`的lag1是原點目前值，標籤在h步之後；不要和以目標列為中心的shift索引混用。STL只描述完整訓練區段，未用作歷史即時特徵。模型只讀歷史value及可提前計算日曆，生成成分是oracle核對資料。

Holt-Winters、Ridge與forest回傳點預測；SARIMAX給指定模型的條件Gaussian90%區間，未包含全部參數、外生或結構不確定性。VAR與Granger是降階預測，不是結構識別。對角W調和與基本conformal秩是小型教學實作，未冒稱完整MinT或ACI。

[資料字典](DATA_DICTIONARY.md)與[驗證紀錄](VERIFICATION.md)保存結果、版本和範圍。


## 第一次建立環境

先確認安裝的是正式Python3.15.2，完整解壓ZIP。建議建立獨立虛擬環境，避免和其他課的套件混用。Windows PowerShell可在解壓後的examples執行：

```powershell
py -3.15 -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-lock.txt
.venv/Scripts/python.exe -m unittest discover -s . -p 'test_*.py' -v
.venv/Scripts/python.exe forecastbench.py --output reports/first-run
```

macOS／Linux以已安裝的Python3.15建立：

```bash
python3.15 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m unittest discover -s . -p 'test_*.py' -v
.venv/bin/python forecastbench.py --output reports/first-run
```

不必啟用環境也可直接使用上述完整直譯器路徑。一般官方安裝含venv；某些嵌入式發行沒有，應改用完整正式安裝。虛擬環境、reports與快取均不放入教材包。

## 常見問題與查核順序

| 現象 | 先檢查與處理 |
| --- | --- |
| No module named某套件 | 核對執行和安裝是否為同一個虛擬環境，使用該環境python執行-m pip。 |
| 找不到run_models.py | 完整解壓後進入examples，不在ZIP預覽器或上一層直接執行。 |
| 拒絕輸出路徑 | 程式刻意不覆寫舊研究；換一個不存在的新目錄。 |
| 最佳化未收斂 | 核對資料長度、尺度、缺值與模型規格，保留失敗；不要只關掉警告當作成功。 |
| MASE或conformal沒有有限值 | 可能是零訓練尺度或校準樣本不足；依課文處理未定義，不能任意補0或小常數。 |
| 季節naive相位不對 | 核對時間格、缺格、週期與欄位排序，不先歸咎於模型。 |
| 重跑數值末位不同 | 先核對版本、種子、原點與單緒BLAS設定，再用合理浮點容差；原始封存雜湊則需完全一致。 |

比較本課封存結果時可設定OPENBLAS_NUM_THREADS、OMP_NUM_THREADS與MKL_NUM_THREADS為1，保留一致計算環境。真實資料的驗證需要重新做，不把合成結果的排名直接搬用。
