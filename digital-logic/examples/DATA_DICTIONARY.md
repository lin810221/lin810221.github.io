# 欄位、單位與介面

GCD輸入a、b與X、Y、result皆為八位無號零到255。狀態0=IDLE、1=RUN、2=HOLD。CSV的edge是本筆交易reset起算的有效邊緣索引；所有狀態值為邊緣後，並非奈秒時間。rst、in_valid和out_ready則為該邊緣所使用的刺激。

in_ready在IDLE有效，out_valid在HOLD有效。接受交易須看同一邊緣前的valid與ready；CSV更新後欄位不能直接當成該邊緣前握手。testbench保存刺激和更新後狀態，Python參考以相同約定逐列比較。result只在out_valid為一時有本筆結果的有效意義。

VCD使用1ns/1ps時基，testbench觀察延遲是排程安排，不代表真實FF的clock-to-Q。hazard案例明列3ns反相與1ns閘延遲，只展示危障機制，不是器件延遲庫。

ALU為四位無號碼，另以二補數規則定義有號溢位。減法Carry表示沒有借位，其他非加減操作的Carry與Overflow為零。FIFO為同時脈、深度四、八位資料、非fall-through，滿時同拍pop可接受push；不是非同步FIFO。

時序參考所有時間使用ns。正skew=capture減launch；對setup有利、對hold不利。每個slack來自單一路徑指定模型，不是實體STA結論。
