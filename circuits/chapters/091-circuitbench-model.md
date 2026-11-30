# CircuitBench專題：用同一拓撲串起三種分析

一個負載RC網路，同時交付直流、掃頻與步階報告。

## 專題規格

來源五伏特、來源電阻一千歐姆、負載一萬歐姆、電容一微法並聯負載，輸出相對0。DC、AC、暫態使用同一組元件，但來源設定分開：DC五伏特，AC一單位形式激勵求傳遞比，暫態五伏特步階與零初值。

## 共同解析基準

$$g_0=\frac{10}{11},\quad\tau=\frac1{1100}\,\mathrm{s},\quad H(s)=\frac{g_0}{1+s\tau},\quad v_o(t)=5g_0(1-e^{-t/\tau}).$$

DC輸出約四點五四五伏特、截止約一百七十五點零七赫茲。這些值互相約束：同一時間常數應同時解釋步階速度與頻率轉折。

## 可下載的報告

`project.py` 實際解DC和61個AC頻點，對照解析式與複功率平衡；另輸出161個解析步階點。`ac.csv` 保留複數實虛部、大小、相角，`step.csv` 保留秒和伏特，`summary.json` 記錄參數與模型界線，`manifest.json` 記錄檔案雜湊。

## 誠實標示資料來源

步階CSV是解析模型取樣，不是小型MNA的暫態積分，也不是量測資料。十四個固定ngspice案例提供不同機制的獨立比對；若要把專題的全部頻點也和ngspice比較，應另外建立同參數網表與驗收，而不是從基礎案例通過推論全部實驗已通過。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大CircuitBench專題：用同一拓撲串起三種分析圖解"><img src="assets/figures/46.svg" alt="5V來源、1k串聯、10k負載與1μF並聯，DC輸出4.545V，τ0.909ms。" loading="lazy"></a><figcaption>CircuitBench：真正的負載RC專題。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「CircuitBench專題：用同一拓撲串起三種分析」讀圖：用同一拓撲比較DC、AC與暫態，核對負載造成的兩種改變。接著回答：專題AC來源一單位、步階來源五伏特，能否把兩份輸出直接當同一振幅比較？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**專題AC來源一單位、步階來源五伏特，能否把兩份輸出直接當同一振幅比較？

<details><summary>展開解析</summary>

不能。AC資料是傳遞比的頻域響應，步階是指定五伏特和初值的時域輸出，需先對齊定義。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab24.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab24.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/lecture-notes/)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
