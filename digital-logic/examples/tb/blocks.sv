`timescale 1ns/1ps
module tb_blocks;
integer checks=0;
reg [3:0] data,a,b;reg [1:0] sel;wire mux;wire [3:0] decoded,shifted;wire [1:0] priority_code;wire valid,lt,eq;integer i,j,k,p;
dl_blocks dut(.*);
initial begin

for(i=0;i<16;i++)for(j=0;j<16;j++)for(k=0;k<4;k++)begin
 data=i;a=i;b=j;sel=k;#1;p=i>=8?3:i>=4?2:i>=2?1:0;
 if(mux!==((i>>k)&1'b1)||decoded!==(4'b1<<k)||shifted!==((a<<k)&4'hf)||priority_code!==p[1:0]||valid!==(i!=0)||lt!==(i<j)||eq!==(i==j))$fatal(1,"blocks");checks++;end

$display("PASS blocks %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
