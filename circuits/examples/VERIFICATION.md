# 執行與驗證紀錄

查核與執行日2026-11-30，Windows隔離Python3.15.2、零第三方依賴，ngspice正式47。版本來源為Python官方發布頁、ngspice官方news/download/manual；沒有把電腦舊環境當最新版本。

## 真正執行

`python test_examples.py`：51項通過。包括複數線性方程、非有限值與維度拒絕、浮接與矛盾理想源、來源方向、四受控源、DC儲能極限、30組固定種子電阻網路守恆、不同方法網目對照、疊加非功率、受控端口、RC/RL連續性、三種阻尼與無損LC、二階ODE有限差分殘差、RMS、複功率、變壓器功率、二埠與不覆寫匯出雜湊。

`python lab01.py` 到 `python lab24.py`：使用各自機制；測試亦逐個呼叫並拒絕NaN JSON。CircuitBench產生61個AC頻點與161個解析步階點；DC、AC均核對解析式與功率。

`python spice_compare.py --ngspice <正式47執行檔> --report ...`：14案例通過，完整紀錄見[JSON結果](spice-results.json)。七個DC網路分別與MNA及解析期待比對；另測SPICE後綴、RC掃頻、RC/RL暫態與RLC三阻尼。每個案例在同一物理時刻比較解析值，誤差有量綱。

## 證據邊界

以上是實際軟體執行。不是硬體接線、示波器量測、運放器件模型、功率電子、EMC、熱設計或安全認證。SPICE和小型MNA同意仍可能共用錯誤物理假設，課文另以守恆、極限和拓撲核對。CI核心無ngspice依賴；可選SPICE驗證需使用者另外安裝正式執行檔。

發布檢查另外涵蓋全站公式、原稿、SVG、離線ZIP與DOM互動；DOM和SVG預覽不等於真實瀏覽器桌面／手機版面驗收。
