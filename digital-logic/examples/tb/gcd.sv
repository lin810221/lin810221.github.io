`timescale 1ns/1ps
module tb_gcd;
integer checks=0;
reg clk=0,rst=1,in_valid=0,out_ready=0;reg [7:0] a=0,b=0;wire in_ready,out_valid;wire [7:0] result,x,y;wire [1:0] state;
integer i,j,guard,held,fd,trace_enabled=0,edge_no=0,trace_a,trace_b;reg [7:0] expected;
dl_gcd dut(.*);
function integer reference_gcd(input integer aa,bb);integer t;begin while(bb!=0)begin t=aa%bb;aa=bb;bb=t;end reference_gcd=aa;end endfunction
task tick;begin #2;clk=1;#1;
 if(trace_enabled)$fdisplay(fd,"%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d",trace_a,trace_b,edge_no,rst,in_valid,out_ready,state,x,y,result,in_ready,out_valid);
 edge_no++;clk=0;#1;end endtask
task transaction(input integer aa,bb,input integer tracing);begin
 a=aa;b=bb;rst=1;in_valid=0;out_ready=0;trace_enabled=tracing;trace_a=aa;trace_b=bb;edge_no=0;tick();rst=0;
 if(!in_ready||out_valid)$fatal(1,"reset handshake");
 in_valid=1;tick();in_valid=0;guard=0;
 while(!out_valid&&guard<300)begin a=8'hfa;b=8'hfb;tick();guard++;end
 expected=reference_gcd(aa,bb);if(!out_valid||result!==expected)$fatal(1,"gcd %d %d",aa,bb);
 for(held=0;held<2;held++)begin tick();if(!out_valid||result!==expected||in_ready)$fatal(1,"backpressure");end
 out_ready=1;tick();if(!in_ready||out_valid)$fatal(1,"consume");out_ready=0;checks++;
end endtask
initial begin

fd=$fopen("gcd-trace.csv","w");if(fd==0)$fatal(1,"trace open");
$fdisplay(fd,"a,b,edge,rst,in_valid,out_ready,state,x,y,result,in_ready,out_valid");
$dumpfile("gcd.vcd");$dumpvars(0,dut);
for(i=0;i<32;i++)for(j=0;j<32;j++)transaction(i,j,0);
transaction(48,18,1);transaction(0,255,1);transaction(255,0,1);transaction(255,1,1);transaction(255,255,1);transaction(89,55,1);
$fclose(fd);

$display("PASS gcd %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
