# 資料與單位契約

所有內部值為SI。固定300K、ni=10^16 m^-3、NA=10^22 m^-3、ND=10^23 m^-3、相對介電常數11.7。n型在右，電位往右增加，主電場為負。電位零點由本質能階參考設定，畫圖可減左端值；常數位移不改變電場。

pn-N.csv：x_m是節點位置；potential_V是電位；n_m3、p_m3是載子體濃度；net_doping_m3是施體減受體，界面節點採左右半控制體平均。N節點有N列。

field-N.csv：x_mid_m是相鄰節點中點；field_V_m是負電位差除間距。N節點有N-1列；不能把它直接對齊第N個電位節點。

summary：built_in是右端減左端電位；peak_field為邊電場絕對值最大；normalized_residual是無因次縮放離散殘差；gauss_error用內部控制體電荷和對應邊通量差除以峰值電荷密度乘總長。後者避免平衡接近零淨電荷時用零作分母，並不是淨電荷相對誤差。

integrated_charge與boundary_flux均為C/m²，理想平衡都接近零；比較要看絕對尺度和規一化方式。mass_action_error是np/ni²與一的最大差。potential_max_difference_to_reference_V使用共同節點對2049網格比較，不是對真實量測的誤差。

source_sha256以原始UTF-8檔案先將CRLF換LF再雜湊，支援跨平台checkout。manifest對產物原始位元組雜湊，換行改變會改雜湊；重新驗證當次產物即可。
