`timescale 1ns/1ps
module tb_counter;
integer checks=0;
reg clk=0,rst=1,en=0,d=0;wire [3:0] count,shift,lfsr;integer i;reg [3:0] ec,es,el;
dl_counter #(.MOD(10)) dut(.*);
task tick;begin #2;clk=1;#1;clk=0;#1;end endtask
initial begin

tick();ec=0;es=0;el=1;rst=0;
for(i=0;i<160;i++)begin en=i%5!=0;d=i%3==0;rst=i==77;
 if(rst)begin ec=0;es=0;el=1;end else if(en)begin ec=(ec+1)%10;es={es[2:0],d};el={el[0]^el[1],el[3:1]};end
 tick();if(count!==ec||shift!==es||lfsr!==el)$fatal(1,"counter");checks++;end

$display("PASS counter %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
