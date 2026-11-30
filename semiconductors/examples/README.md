# 半導體物理與元件：選讀數值工具

主線讀圖與手算不需要程式。此包提供標準函式庫模型、47項測試與真正的一維平衡Poisson求解器，並附300K固定參數的實際CSV；不是量測資料或完整偏壓TCAD。

## 從零執行

安裝[Python3.15.2正式版](https://www.python.org/downloads/release/python-3152/)，完整解壓ZIP，進入examples。Windows：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_models.py --list
.venv\Scripts\python.exe run_models.py pn
.venv\Scripts\python.exe test_examples.py
.venv\Scripts\python.exe devicebench.py --output reports/first
```

macOS／Linux改用`python3.15 -m venv .venv`與`.venv/bin/python`。不需pip、GPU或API key。若找不到版本，先檢查`python --version`，不要以其他環境的成功冒充指定版本實測。

## 入口與產物

`run_models.py --list`列12個獨立示範，所有數值的SI單位寫在鍵名；mos與surface固定300K教學ni，與變溫示意分開。`devicebench.py`依序求257、513、1025節點並與2049節點比較；產生三份節點CSV、三份邊電場CSV、summary和manifest。

輸出目錄必須不存在；再次執行請使用新名稱。所有檔案只在指定目錄產生，不會覆寫已記錄證據。修改源碼後會產生新來源雜湊，請保留版本與參數。

## 常見問題

找不到模組：確認完整解壓，勿只拿一個py檔。路徑有空白：完整路徑加引號。求解失敗：先查模型範圍、邊界與單位，不要降低判準掩蓋；程式對超出節點、摻雜或區域條件的輸入明確失敗。接觸太近會拒絕，不會假裝有遠端準中性區。

本專題固定等溫300K、非簡併與完全游離，不支持一般偏壓電流、量子、簡併或自熱。[資料字典](DATA_DICTIONARY.md)解釋欄位，[驗證](VERIFICATION.md)記實測邊界。
