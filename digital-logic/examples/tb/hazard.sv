`timescale 1ns/1ps
module tb_hazard;
integer checks=0;
reg a=1,b=1,c=1;wire raw,safe;
dl_hazard dut(.*);
initial begin

#10;if(raw!==1||safe!==1)$fatal(1,"initial");checks++;
a=0;#2.1;if(raw!==0||safe!==1)$fatal(1,"hazard should appear only on uncovered path");checks++;
#4;if(raw!==1||safe!==1)$fatal(1,"settled");checks++;

$display("PASS hazard %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
