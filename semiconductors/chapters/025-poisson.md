# Poisson方程：電荷如何建立電位

先求帶符號電荷，再使用邊界積分，不能憑圖形猜能帶。

## 電場與電位的連結

$$
\frac{dE}{dx}=\frac\rho\epsilon,\qquad
E=-\frac{d\psi}{dx},\qquad
\frac{d^2\psi}{dx^2}=-\frac\rho\epsilon.
$$

$\epsilon$是均勻材料介電常數，$\rho=q(p-n+N_D^+-N_A^-)$。若介電常數隨位置變化，應使用位移場形式，不能直接把常數移到微分外。積分會引入常數，需靠接觸電位、邊界電場與介面條件決定。

## 看斜率而非只看高低

正電荷區電場斜率為正，電位曲率為負；負電荷區反之。某點電位為零不代表電場為零，因為電場看的是斜率。設定電位零點只是參考選擇，不會改變電場。

均勻正電荷$\rho_0$在寬度$L$區域內，若左端$E(0)=0$，則$E(L)=\rho_0L/\epsilon$。電位差為$-\rho_0L^2/(2\epsilon)$，其符號來自場與電位的定義。

局部電中性近似能讓體區分析簡化，但接面、表面與介面正是需要保留空間電荷的地方。把整個元件都設成電中性，會抹掉內建場與MOS控制的核心機制。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/19.svg" target="_blank" rel="noopener" aria-label="放大由電荷推到電場與能帶"><img src="assets/figures/19.svg" alt="電荷經Poisson和積分得到電場、電位再得到電子能帶，兩次積分都需要邊界。" loading="lazy"></a><figcaption>材料介電常數改變時，先用位移場與介面條件。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「Poisson方程：電荷如何建立電位」：在每個箭頭補出微分或積分關係，指出介面電荷改變哪個邊界。接著回答：電位曲線某點穿過零，能否推論該處沒有電場？</p></div>

**練習：**電位曲線某點穿過零，能否推論該處沒有電場？

<details><summary>展開解析</summary>

不能。電場由電位斜率決定，和選定的零點無關。

</details>

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
