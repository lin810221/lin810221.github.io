`timescale 1ns/1ps
module tb_detector;
integer checks=0;
reg clk=0,rst=1,bit_in=0;wire hit;wire [1:0] state;integer i,j;reg [3:0] history;reg expected;
dl_detector dut(.*);
task tick;begin #2;clk=1;#1;clk=0;#1;end endtask
initial begin

for(i=0;i<256;i++)begin rst=1;tick();rst=0;history=0;
 for(j=7;j>=0;j--)begin bit_in=(i>>j)&1;history={history[2:0],bit_in};expected=(j<=4&&history==4'b1011);tick();if(hit!==expected)$fatal(1,"sequence %d bit %d",i,j);checks++;end end

$display("PASS detector %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
