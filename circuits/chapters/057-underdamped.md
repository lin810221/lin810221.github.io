# 欠阻尼步階：包絡、過衝與振盪

複共軛根給出衰減振盪，初始條件決定正弦和餘弦係數。

## 欠阻尼零初值步階

固定來源 $V_s$、串聯RLC、電容輸出且兩狀態初始零，令 $\omega_d=\sqrt{\omega_0^2-\alpha^2}$：

$$v_C(t)=V_s\left[1-e^{-\alpha t}\left(\cos\omega_dt+\frac\alpha{\omega_d}\sin\omega_dt\right)\right].$$

包絡由 $e^{-\alpha t}$ 控制，振盪角頻率為阻尼自然頻率 $\omega_d$，小於無阻尼自然頻率。非零初值會改變係數，不能直接沿用這個特定步階式。

## 峰值和過衝

對上述標準二階模型，第一峰時間和相對過衝為

$$t_p=\frac\pi{\omega_d},\qquad M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}}.$$

四歐姆固定例中阻尼比零點二，第一峰約三點二零六毫秒，過衝約百分之五十二點六六，峰值約一點五二七伏特。

## 為何電容可超過來源

電感和電容交換能量，使個別元件電壓可暫時高於來源；這不代表總能量被放大。用瞬間KVL看，其他元件電壓會補回代數和。實體耐壓與寄生效應在過衝設計中不可忽略。

## 指標的適用範圍

有額外零點、多個極點、飽和或不同輸出時，峰值與過衝公式可能不再相同。不要只看曲線似乎振盪，就反推出這組標準參數。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener" aria-label="放大欠阻尼步階：包絡、過衝與振盪圖解"><img src="assets/figures/29.svg" alt="固定10mH與100μF，R為4、20、40Ω時分別欠阻尼、臨界與過阻尼。" loading="lazy"></a><figcaption>三種阻尼來自不同極點。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「欠阻尼步階：包絡、過衝與振盪」讀圖：比較是否振盪、超越量與回復速度，不以曲線顏色判斷。接著回答：阻尼比零點二的標準二階零初值步階，過衝是否代表產生額外能量？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**阻尼比零點二的標準二階零初值步階，過衝是否代表產生額外能量？

<details><summary>展開解析</summary>

不是；儲能元件交換能量可使電容電壓暫高於來源，仍符合瞬時KVL和功率平衡。過衝約52.66%。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab16.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab16.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
