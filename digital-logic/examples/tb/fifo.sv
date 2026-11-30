`timescale 1ns/1ps
module tb_fifo;
integer checks=0;
reg clk=0,rst=1,push=0,pop=0;reg [7:0] data=0;wire [7:0] head;wire empty,full;wire [2:0] count;integer i,j,n;reg take,put;reg [7:0] model[0:4];
dl_fifo dut(.*);
task tick;begin #2;clk=1;#1;clk=0;#1;end endtask
initial begin

tick();rst=0;n=0;
for(i=0;i<1024;i++)begin
 push=(i<=6)?1:i%3!=0;pop=(i<6)?0:i%4!=0;data=(i*37)%256;#1;
 if(count!==n[2:0]||empty!==(n==0)||full!==(n==4)||(n>0&&head!==model[0]))$fatal(1,"fifo before");
 take=pop&&n>0;put=push&&(n<4||take);
 if(take)begin for(j=0;j<n-1;j++)model[j]=model[j+1];n=n-1;end
 if(put)begin model[n]=data;n=n+1;end
 tick();if(count!==n[2:0]||(n>0&&head!==model[0]))$fatal(1,"fifo after %d",i);checks++;end

$display("PASS fifo %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
