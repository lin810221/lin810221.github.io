`timescale 1ns/1ps
module tb_memory;
integer checks=0;
reg clk=0,rst=1,we=0;reg [1:0] wa=0,ra=0;reg [7:0] wd=0;wire [7:0] rd;integer i,j;reg [7:0] refmem[0:3];
dl_memory dut(.*);
task tick;begin #2;clk=1;#1;clk=0;#1;end endtask
initial begin

tick();for(i=0;i<4;i++)refmem[i]=0;rst=0;
for(i=0;i<64;i++)begin wa=i%4;wd=(i*37)%256;we=i%3!=0;if(we)refmem[wa]=wd;tick();
 for(j=0;j<4;j++)begin ra=j;#1;if(rd!==refmem[j])$fatal(1,"memory");checks++;end end

$display("PASS memory %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
