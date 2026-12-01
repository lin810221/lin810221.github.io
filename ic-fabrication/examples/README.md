# IC製程：選讀估計與FabFlowBench

核心讀圖與80題練習不需要程式。本包有12個解析／資料入口、46項測試、實際QR擬合和明列合成DOE證據；不包含真實晶圓量測、工具recipe或校準TCAD。

## 從零執行

安裝[Python3.15.2正式版](https://www.python.org/downloads/release/python-3152/)，完整解壓進入examples。Windows：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_models.py --list
.venv\Scripts\python.exe run_models.py etch
.venv\Scripts\python.exe test_examples.py
.venv\Scripts\python.exe fabbench.py --output reports/first
```

macOS／Linux用`python3.15 -m venv .venv`與`.venv/bin/python`。不需pip、GPU或API key。先核對python版本；不要把其他環境結果記成指定版本實測。

## 資料來源與產物

全部DOE資料由fab_core明列二次律及對稱擾動生成。design有18筆、9組設定各兩筆，run為檔案索引而非建議實驗順序。holdouts是五個已知合成真值的比較點；window有1681個編碼點。summary記Python、模型、限制、來源雜湊；manifest記四份產物原始位元組雜湊。

CD和殘厚均為nm；其餘解析工具使用明列SI。輸出CSV和JSON固定LF，來源雜湊以CRLF轉LF後計算，跨平台checkout可比對。

## 重現與排錯

輸出目錄必須不存在，請為新執行使用新名稱。找不到fab_core時確認完整解壓、所在目錄與檔案完整。編碼因子不能超出負一至一；程式拒絕秩不足設計。不要為了擬合成功把失敗資料刪掉或改標合格。

二次律精準還原是資料構造的結果，不代表真實製程已預測。987個可行網格點不是量產良率；真實應用還需校準、量測、變異分布和確認批次。見[資料字典](DATA_DICTIONARY.md)與[實際驗證](VERIFICATION.md)。
