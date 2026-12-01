# 訊號與系統中英名詞

## 訊號 · Signal

隨一個或多個自變數變化、承載資訊的量。

## 系統 · System

把輸入與狀態映射為輸出的規則。

## 連續時間 · Continuous time

時間自變數可取連續實值。

## 離散時間 · Discrete time

自變數是整數索引，不表示振幅也已量化。

## 取樣間隔 · Sampling interval

相鄰均勻樣本的物理時間差。

## 取樣率 · Sample rate

每秒取得的樣本數，需與資料一起保存。

## 索引起點 · Index origin

有限陣列第一個數值對應的實際整數索引。

## 支撐 · Support

訊號可能非零的自變數集合。

## 能量訊號 · Energy signal

全時間平方模積分或和有限且非零。

## 平均功率 · Average power

依指定時間窗極限定義的平方模平均。

## RMS · Root mean square

平方平均後開根，需註明平均區域。

## 複數 · Complex number

以實部與虛部保留兩個正交分量。

## 共軛 · Conjugate

保留實部、反轉虛部符號。

## 模長 · Magnitude

複數到原點的距離。

## 相位 · Phase

複數方向角，需選分支與單位。

## Euler公式 · Euler formula

把複指數連到餘弦與正弦。

## 相量 · Phasor

同一頻率下以複數振幅表達大小與相位。

## 正交 · Orthogonality

依指定內積為零，不是只看曲線外觀。

## 內積 · Inner product

結合兩訊號的積分或求和，複數情況含共軛。

## 單位階躍 · Unit step

在指定邊界前後由零切換為一。

## Dirac脈衝 · Dirac impulse

以作用在測試函數上的面積權重定義的廣義函數。

## 離散單位脈衝 · Kronecker impulse

原點為一、其餘整數點為零的普通序列。

## 矩形脈衝 · Rectangular pulse

有限區間維持固定高度的訊號。

## sinc · Normalized sinc

本課採零點在非零整數、原點值一的歸一化版本。

## 週期 · Period

平移一段正長度後訊號完全重合。

## 基本週期 · Fundamental period

存在時最小的正週期。

## Hz · Hertz

每秒週期數。

## 角頻率 · Angular frequency

每秒相位變化的弧度數。

## 數位角頻率 · Digital angular frequency

每樣本相位變化的弧度數。

## 頻率等價類 · Frequency equivalence

離散複指數的角頻率相差整圈便有相同樣本。

## 延遲 · Delay

把訊號向較大的時間或索引移動。

## 提前 · Advance

把訊號向較小的時間或索引移動。

## 時間反轉 · Time reversal

反轉自變數方向。

## 時間伸縮 · Time scaling

改變自變數比例；離散情況需處理非整數索引。

## 奇部 · Odd part

反轉後變號的分量。

## 偶部 · Even part

反轉後不變的分量。

## 共軛對稱 · Conjugate symmetry

反轉頻率後等於原頻譜共軛的關係。

## 線性 · Linearity

同時滿足齊次性與可加性的算子性質。

## 時不變 · Time invariance

輸入延遲與輸出延遲可交換。

## 因果 · Causality

輸出不依賴未來輸入。

## 無記憶 · Memoryless

輸出只依賴同時刻輸入。

## BIBO穩定 · BIBO stability

每個有界輸入都產生有界輸出。

## LTI · Linear time invariant

線性且時不變，零狀態時可用脈衝響應描述。

## 脈衝響應 · Impulse response

零狀態系統對單位脈衝的輸出。

## 階躍響應 · Step response

零狀態系統對單位階躍的輸出。

## 疊加 · Superposition

線性系統對加權輸入和的輸出等於加權輸出和。

## 卷積 · Convolution

翻轉平移後的逐點乘積積分或求和。

## 完整卷積 · Full convolution

保留兩有限支撐相加後的所有輸出。

## 循環卷積 · Circular convolution

依指定週期回捲的卷積。

## 相關 · Correlation

用滑動內積比較相似度，複數情況含共軛。

## 延遲索引 · Lag

相關中相對移位的索引，正負號依定義。

## 零狀態響應 · Zero-state response

初始儲能或歷史為零時由輸入造成的響應。

## 零輸入響應 · Zero-input response

輸入為零時由初始狀態造成的響應。

## 總響應 · Total response

線性問題中零狀態與零輸入部分之和。

## 自然模態 · Natural mode

齊次方程所容許的基本動態。

## 特徵根 · Characteristic root

決定自然指數或幾何模式的根。

## 重根 · Repeated root

重複極點，對應額外時間或索引多項式。

## 狀態空間 · State space

用一階向量方程保存內部狀態的表達。

## 傅立葉級數 · Fourier series

以離散諧波描述週期訊號。

## 基頻 · Fundamental frequency

由基本週期決定的最低共同頻率尺度。

## 諧波 · Harmonic

基頻整數倍成分。

## 級數係數 · Series coefficient

依指定正交與比例約定投影得到的權重。

## Gibbs現象 · Gibbs phenomenon

截斷級數在跳躍附近保留局部過衝。

## CTFT · Continuous-time Fourier transform

對連續時間作積分、得到連續頻率表示。

## DTFT · Discrete-time Fourier transform

對整數索引求和、得到連續且週期的頻率表示。

## DFT · Discrete Fourier transform

有限長資料的有限頻率座標變換。

## FFT · Fast Fourier transform

加速計算DFT的一類演算法。

## radix-2 · Radix-2 FFT

以二分奇偶索引構成的FFT方法。

## 蝶形 · Butterfly

FFT中結合兩個子結果的運算結構。

## Parseval · Parseval identity

依轉換比例對應時域與頻域能量。

## 頻譜 · Spectrum

頻率域的複數分量或依定義取出的幅度、功率表示。

## 幅度頻譜 · Magnitude spectrum

複數頻譜的模長，丟掉相位。

## 相位頻譜 · Phase spectrum

頻譜的角度，零幅度處無唯一相位。

## 分布 · Distribution

以對測試函數作用定義的廣義函數框架。

## 主值 · Principal value

對奇異積分採對稱極限的特定定義。

## 對偶 · Duality

在一致比例約定下交換時間和頻率函數形式的性質。

## 不確定關係 · Time-frequency uncertainty

指定二階矩寬度下的時間頻率集中限制。

## 頻率格點 · Frequency bin

有限DFT評估的離散頻率位置。

## 單邊振幅 · One-sided amplitude

將實數訊號正負頻率合併後的幅度表示，端點需特別處理。

## Nyquist頻率 · Nyquist frequency

均勻取樣率的一半，邊界相位仍有歧義。

## 頻譜洩漏 · Spectral leakage

有限觀測窗使成分散到多個頻率位置。

## 主瓣 · Main lobe

窗頻譜或濾波響應的主要集中區域。

## 旁瓣 · Side lobe

主集中區之外的次要起伏。

## 補零 · Zero padding

在有限資料後填零以改變計算長度，不新增量測。

## 相干記錄 · Coherent record

觀測長度使所關心音調落在DFT整數格點。

## 窗函數 · Window

觀測或設計中對資料施加的有限權重。

## 週期Hann · Periodic Hann

適用週期DFT記錄的一種餘弦窗。

## 對稱Hamming · Symmetric Hamming

適用有限對稱FIR設計的一種窗。

## 相干增益 · Coherent gain

窗權重的平均值，用於特定音調幅度校正。

## 取樣定理 · Sampling theorem

帶限等理想條件下均勻樣本可唯一重建的結果。

## 頻譜副本 · Spectral replica

脈衝取樣後按取樣頻率間距重複的頻譜。

## 混疊 · Aliasing

不同來源頻率留下相同樣本的不可辨識。

## 帶限 · Bandlimited

頻譜在指定有限頻率範圍之外為零。

## 抗混疊 · Anti-aliasing

在取樣或降採樣前抑制會折返的成分。

## 重建 · Reconstruction

在明確假設下由樣本估計連續訊號。

## 插值 · Interpolation

建立通過指定樣本點的函數，不一定等於原訊號。

## ADC · Analog-to-digital converter

包含取樣與振幅編碼等環節的轉換設備。

## 量化 · Quantization

把振幅限制到有限碼階。

## 剪裁 · Clipping

超出可表示範圍後被截到界限的非線性。

## 時鐘抖動 · Clock jitter

取樣時間的變動，影響依訊號斜率而異。

## AM · Amplitude modulation

以訊息改變載波振幅的調變方式。

## 邊帶 · Sideband

調變後出現在載波兩側的訊息頻譜。

## 同步解調 · Synchronous demodulation

使用相關頻率和相位載波把訊息搬回基頻。

## 拉普拉斯轉換 · Laplace transform

以複指數加權積分表示連續訊號。

## Z轉換 · Z transform

以複數幾何權重求和表示離散序列。

## ROC · Region of convergence

原始轉換積分或和真正收斂的複變數區域。

## 雙側轉換 · Bilateral transform

包含完整時間軸或所有整數索引的轉換。

## 單側轉換 · Unilateral transform

從指定起點求轉換，需保留初值邊界項。

## 極點 · Pole

約分後有理式分母的非可去奇異點。

## 零點 · Zero

傳遞有理式分子的根，需注意相消與增益。

## 單位圓 · Unit circle

Z平面模長為一的圓，連到DTFT。

## 傳遞函數 · Transfer function

指定零初始狀態下的輸入輸出轉換比。

## 內部穩定 · Internal stability

內部狀態在相應輸入與初值條件下的穩定性。

## 最小實現 · Minimal realization

不含不可控制或不可觀測冗餘模式的狀態實現。

## 相消 · Pole-zero cancellation

分子分母公共因子消去，不保證所有內部模式消失。

## 終值定理 · Final value theorem

滿足極點條件時由轉換求時間極限的方法。

## FIR · Finite impulse response

脈衝響應具有有限支撐的濾波器。

## IIR · Infinite impulse response

一般具有無限長脈衝尾巴的遞迴濾波器。

## 線性相位 · Linear phase

在指定頻帶相位對頻率為線性，常對應固定延遲。

## 群延遲 · Group delay

未包裹相位對角頻率負導數。

## 相位解纏 · Phase unwrapping

在可靠連續頻帶移除整圈跳躍的數值操作。

## 通帶 · Passband

規格指定欲保留頻率的區域。

## 阻帶 · Stopband

規格指定需抑制頻率的區域。

## 過渡帶 · Transition band

通帶與阻帶之間的轉換區域。

## 前後向濾波 · Forward-backward filtering

離線雙向策略，理想內部幅度平方且相位相消。

## ZOH · Zero-order hold

每個取樣區間保持輸入常數的模型。

## Euler法 · Forward Euler

以前向差分近似導數的離散化。

## 梯形積分 · Trapezoidal rule

以分段梯形估計積分，收斂階依平滑與邊界而定。

## 浮點誤差 · Floating-point error

有限精度與運算次序造成的數值差。

## PCM16 · 16-bit PCM

以16位有號整數保存每個音訊樣本的格式。

## SHA-256 · SHA-256

檔案一致性雜湊，不是模型正確性的證明。

## SignalBench · SignalBench

本課原創合成訊號、數值演算法和輸出驗證專題。
