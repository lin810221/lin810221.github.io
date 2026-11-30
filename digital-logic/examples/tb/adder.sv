`timescale 1ns/1ps
module tb_adder;
integer checks=0;
reg [3:0] a,b;reg cin;wire [3:0] y;wire carry,overflow;integer i,j,k,total,signed_total;reg expv;
dl_adder dut(.*);
initial begin

for(i=0;i<16;i++)for(j=0;j<16;j++)for(k=0;k<2;k++)begin
 a=i;b=j;cin=k;#1;total=i+j+k;signed_total=(i>=8?i-16:i)+(j>=8?j-16:j)+k;expv=(signed_total>7||signed_total< -8);
 if({carry,y}!==total[4:0]||overflow!==expv)$fatal(1,"adder %d %d %d",i,j,k);checks++;end

$display("PASS adder %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
