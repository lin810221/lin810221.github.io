# 資料與單位

design.csv是原創合成資料，沒有實際晶圓、廠商或設備量測。dose_coded、focus_coded是無因次負一至一；不提供對應工具設定。run只是canonical索引，replicate是一組對稱擾動的兩筆標記，不是隨機化實驗執行順序。cd_nm與resist_nm的單位是nm。

合成律：CD由截距40、劑量係數負2、交互0.8、劑量平方0.6與焦距平方4構造；殘厚截距90、劑量負8、交互1.5與焦距平方負10。擾動依設計格點固定，在同組兩筆符號相反。它是可重現教學擾動，不代表真實噪聲分布。

holdouts.csv列五個新編碼位置、合成真值與二次／線性CD預測；真值來自相同已知律，所以小誤差不是獨立真實製程驗證。window.csv有41乘41點；passes依CD38至42nm且殘厚至少75nm判斷。10^-9nm容差只排除浮點捨入，並非物理裕量或量測誤差。

summary中features明列係數順序；sse為殘差平方和，單位為對應回應單位平方；degrees_of_freedom是列數減參數數。passing_grid_points只描述網格，不代表機率或觀測良率。source_sha256統一文字換行後計算，manifest對產物原始bytes計算。

解析入口的氧化、植入與擴散使用教學參數；Gaussian植入在半空間歸一化但未含channeling、損傷與活化；能力入口用樣本標準差描述，不宣稱within製程能力；良率入口只計明列缺陷模型。
