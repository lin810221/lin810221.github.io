# AnalogBench：完整共射極前置放大器

用同一拓撲連起偏壓、來源負載、頻率、失真與雜訊。

## 原創規格

九伏特供電，分壓六十八千／十五千，集極三點三千歐姆，射極一百加九百歐姆，九百歐姆並一百微法。來源內阻一千，輸入耦合一微法，輸出耦合十微法，負載十千歐姆。訊號一千赫茲，小大兩個輸入峰值分別五毫伏和二百毫伏。

## 兩層模型

手算QN式略Early和高頻寄生，求偏壓約零點八一零毫安、$V_{CE}$約五點五零九伏特，中頻來源增益約負十六點一四。SPICE專題QP加入Early、接面電容與傳輸時間，故不強迫逐位等於簡化手算。

## 守恆與工作區

DC從節點和電阻反推各電流，檢查

$$I_E-I_C-I_B\approx0,\qquad 0<V_E<V_B<V_C<V_{CC}.$$

AC則求來源到輸出複數比；暫態檢查小振幅基波是否接近AC預測，再觀察大振幅偏離。每種觀測保留來源定義和單位。

## 完成的功能

專題可匯出DC摘要、85個AC頻點、小大訊號時間資料、噪聲密度和SHA256清單。真實SPICE需明確給執行檔路徑；沒有提供時只輸出手算近似，並清楚標示未執行模擬。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大AnalogBench：完整共射極前置放大器圖解"><img src="assets/figures/46.svg" alt="九伏特BJT前置放大器，以分壓偏壓、射極退化、耦合與負載構成完整主線。" loading="lazy"></a><figcaption>AnalogBench的偏壓與訊號路徑。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「AnalogBench：完整共射極前置放大器」讀圖：先解DC，再辨識交流旁路後留下哪一段射極電阻。再按本節條件回答：專題手算和QP模擬略有差異，為何不直接把較完整模型的寄生關掉來湊相同？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**專題手算和QP模擬略有差異，為何不直接把較完整模型的寄生關掉來湊相同？

<details><summary>展開解析</summary>

應先解釋模型層次與條件；手算提供可檢查近似，QP保留額外效應，差異本身能幫助學習，不需隱藏。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab24.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab24.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
