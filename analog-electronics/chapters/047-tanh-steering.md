# BJT差動轉向：由指數比得到tanh

完整轉向非線性和零差動小訊號是同一模型的兩個尺度。

## 匹配指數模型

在兩顆主動、同溫度與匹配條件下，電流比由差動電壓指數決定。令集極總電流 $I_T'=\alpha_FI_{tail}$，

$$I_{C1}=\frac{I_T'}2\left[1+\tanh\frac{v_d}{2V_T}\right],\qquad I_{C2}=I_T'-I_{C1}.$$

尾源定義為射極總電流，因此有限$\beta$時要有 $\alpha_F=\beta/(\beta+1)$，不能把兩種總量混在一起。

## 小訊號極限

零差動附近，差動電流斜率為 $I_T'/(2V_T)$。若尾電流兩毫安、$\beta$一百，零差動時每顆約零點九九零一毫安。差動電壓增加到數個熱電壓，逐漸出現電流轉向，線性斜率不再足以描述。

## 單端與差動輸出

相同電阻負載下，單端集極電壓變動為相應電流變動乘負電阻；兩端相減還要核對順序與倍數。若某一側掉入飽和，整個tanh前提已失效。

## 驗證

選讀程式查電流總和、正負差動對稱與零點斜率；固定SPICE案例用一點六一與一點五九伏特基極、兩毫安尾源作直接對照。這些不包含失配與溫度梯度。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener" aria-label="放大BJT差動轉向：由指數比得到tanh圖解"><img src="assets/figures/29.svg" alt="理想匹配BJT尾電流兩毫安、β100，差動電壓增加時一側逐漸接管電流。" loading="lazy"></a><figcaption>差動轉向的tanh關係。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「BJT差動轉向：由指數比得到tanh」讀圖：指出小訊號區與完全轉向區，計算零差動時每支路電流。再按本節條件回答：兩毫安尾源、β一百、零差動時，每顆集極是否正好一毫安？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**兩毫安尾源、$\beta$一百、零差動時，每顆集極是否正好一毫安？

<details><summary>展開解析</summary>

約0.990099毫安，因集極總和是尾電流乘 $100/101$，另外部分是基極電流。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab15.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab15.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
