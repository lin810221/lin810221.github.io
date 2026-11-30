`timescale 1ns/1ps
module tb_gates;
integer checks=0;
reg a,b,s;wire ya,yo,yx,yn,ym;integer i;reg [3:0] vals;
dl_gates dut(.*);
initial begin

for(i=0;i<8;i=i+1)begin {a,b,s}=i;#1;
 if(ya!==(a&b)||yo!==(a|b)||yx!==(a^b)||yn!==(~a)||ym!==(s?b:a))$fatal(1,"gate mismatch");checks=checks+1;end
a=0;b=1'bx;#1;if(ya!==0||yo!==1'bx)$fatal(1,"unknown dominance");checks++;
a=1;b=1'bz;#1;if(yo!==1||yx!==1'bx)$fatal(1,"Z is not a boolean");checks++;
a=1;b=1;s=1'bx;#1;if(ym!==1)$fatal(1,"conditional merge");checks++;
a=0;b=1;s=1'bx;#1;if(ym!==1'bx)$fatal(1,"conditional ambiguity");checks++;
a=1'bz;b=1'bz;s=1'bx;#1;if(ym!==1'bz)$fatal(1,"merged Z");checks++;

$display("PASS gates %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
