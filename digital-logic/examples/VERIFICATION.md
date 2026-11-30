# 實際執行與驗證邊界

2026-11-30，Windows隔離Python3.15.2，官方MSYS2 UCRT64 Icarus Verilog13.0與配套vvp13.0。全部Python工具為標準函式庫。

- 45項參考模型測試通過：完整四位加減、所有三變數二值函數化簡、Gray、四態、timing符號、序列、FIFO、彈性槽與GCD邊界。
- 12個真正編譯並執行的HDL案例，合計8697次檢查。[原始摘要](verification/summary.json)列每個案例和原稿SHA256。
- GCD測試1024組小輸入及6個邊界／專題交易；6組實際CSV共303筆狀態與Python逐拍相同。每個交易測reset、忙碌隔離與兩拍背壓。
- 3個故意錯誤副本被相應testbench拒絕：Carry代替Overflow、滿FIFO拒絕同拍替換、GCD受阻時丟棄結果。[紀錄](verification/mutations.json)不混入正式RTL。

前述全枚舉只對明列的小輸入空間成立；序列、參數、實體故障與所有可能輸入不因此全部被證明。故意錯誤僅驗證對三類缺陷的敏感度，不是形式等價證明。

沒有實體綜合、佈局繞線、STA、FPGA燒錄、器件門檻量測或類比亞穩態驗收。DOM、公式和SVG預覽與實際瀏覽器版面分開記錄；本次無可用連接瀏覽器。來源、套件和工具基準見study/versions.json（位於課程學習包）。
