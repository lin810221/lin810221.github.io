`timescale 1ns/1ps
module tb_alu;
integer checks=0;
reg [3:0] a,b;reg [2:0] op;wire [3:0] y;wire carry,overflow,zero,negative;integer i,j,k,expected,full,ss;reg ec,ev;
dl_alu dut(.*);
initial begin

for(i=0;i<16;i++)for(j=0;j<16;j++)for(k=0;k<8;k++)begin
 a=i;b=j;op=k;ec=0;ev=0;
 case(k)
 0:begin full=i+j;expected=full%16;ec=full>=16;ss=(i>=8?i-16:i)+(j>=8?j-16:j);ev=ss>7||ss< -8;end
 1:begin expected=(i-j)&15;ec=i>=j;ss=(i>=8?i-16:i)-(j>=8?j-16:j);ev=ss>7||ss< -8;end
 2:expected=i&j;3:expected=i|j;4:expected=i^j;5:expected=(i<<1)&15;6:expected=i>>1;7:expected=i<j;
 endcase
 #1;if(y!==expected[3:0]||carry!==ec||overflow!==ev||zero!==(expected==0)||negative!==expected[3])$fatal(1,"alu op %d a %d b %d",k,i,j);checks++;end

$display("PASS alu %0d",checks);$finish;
end
initial begin #1000000;$fatal(1,"timeout");end
endmodule
