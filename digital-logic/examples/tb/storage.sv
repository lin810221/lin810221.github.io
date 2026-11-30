`timescale 1ns/1ps
module tb_storage;
integer checks=0;
reg clk=0,rst=1,en=0,d=0;wire latch_q,ff_q;integer i;reg expff,explatch;
dl_storage dut(.*);
task tick;begin #2;clk=1;#1;clk=0;#1;end endtask
initial begin

tick();expff=0;en=1;d=1;#1;explatch=1;if(latch_q!==1||ff_q!==0)$fatal(1,"transparency");checks++;
rst=0;tick();expff=1;if(ff_q!==1)$fatal(1,"sampling");checks++;
en=0;d=0;#1;if(latch_q!==1)$fatal(1,"latch hold");checks++;
for(i=0;i<64;i++)begin en=i%3!=0;d=(i>>1)&1;rst=i%17==0;#1;if(en)explatch=d;if(rst)expff=0;else if(en)expff=d;tick();
 if(latch_q!==explatch||ff_q!==expff)$fatal(1,"storage %d",i);checks++;end

$display("PASS storage %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
