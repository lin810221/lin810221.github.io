`timescale 1ns/1ps
module tb_elastic;
integer checks=0;
reg clk=0,rst=1,in_valid=0,out_ready=0;reg [7:0] in_data=0;wire in_ready,out_valid;wire [7:0] out_data;integer i;reg rv,ready;reg [7:0] rd;
dl_elastic dut(.*);
task tick;begin #2;clk=1;#1;clk=0;#1;end endtask
initial begin

tick();rv=0;rd=0;rst=0;
for(i=0;i<512;i++)begin in_valid=i%3!=0;out_ready=i%7>=3;in_data=i%256;#1;ready=!rv||out_ready;
 if(in_ready!==ready||out_valid!==rv||(rv&&out_data!==rd))$fatal(1,"elastic pre");
 if(ready)begin rv=in_valid;if(in_valid)rd=in_data;end
 tick();if(out_valid!==rv||(rv&&out_data!==rd))$fatal(1,"elastic post");checks++;end

$display("PASS elastic %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
