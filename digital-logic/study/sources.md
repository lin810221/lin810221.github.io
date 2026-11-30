# 原始來源與查核

查核2026-11-30。圖、文字、RTL與算例為本課原創，以下來源供核對基礎範圍與工具事實，未複製他人插圖。

- [MIT 6.004，2017](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)：數位抽象、組合、循序、FSM及資料路徑的基礎課綱。
- [TI SZZA036C](https://www.ti.com/lit/an/szza036c/szza036c.pdf)：2016-06修訂，輸入輸出門檻、工作條件及資料表解讀，非2026新版本。
- [Icarus正式13.0](https://github.com/steveicarus/iverilog/releases/tag/v13_0)：2026-03-02正式發布；與2025開發snapshot分開。
- [Icarus13發布說明](https://steveicarus.github.io/iverilog/releases/v13-0-release-note.html)、[起步](https://steveicarus.github.io/iverilog/usage/getting_started.html)、[安裝](https://steveicarus.github.io/iverilog/usage/installation.html)：編譯器、vvp及版本配對。
- [官方MSYS2套件](https://packages.msys2.org/packages/mingw-w64-ucrt-x86_64-iverilog)：1~13.0-2，套件2026-04-04建置；工具正式版和套件修訂不混稱。
- [Accellera提供的IEEE標準入口](https://www.accellera.org/downloads/ieee)：IEEE1800-2023是標準基準，不代表Icarus完整支援其中所有語法。
- [Altera亞穩態分析](https://docs.altera.com/r/docs/683082/25.1/quartus-prime-pro-edition-user-guide/metastability-analysis-in-the-quartus-prime-software?contentId=3CBUkHSAI_WP06VDKqCqNQ)：頁面標示2026-05-13，說明同步鏈與機率界線；本課沒有執行Quartus實體分析。
- [Python3.15.2](https://www.python.org/downloads/release/python-3152/)：選讀工具，2026-10-25發布。

手算timing與功耗參數為教學自訂；沒有假造器件頻率、功耗或MTBF。瀏覽器前17實驗為參考模型，最後一個重播真正CSV；兩者來源清楚分開。
