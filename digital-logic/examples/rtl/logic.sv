// Original portable teaching RTL. No FPGA pins or technology timing claims.
`timescale 1ns/1ps
module dl_gates(input logic a,b,s, output wire ya,yo,yx,yn,ym);
 assign ya=a&b; assign yo=a|b; assign yx=a^b; assign yn=~a; assign ym=s?b:a;
endmodule
module dl_adder(input logic [3:0] a,b,input logic cin,output wire [3:0] y,output wire carry,overflow);
 wire [4:0] wide={1'b0,a}+{1'b0,b}+{4'b0,cin};
 assign {carry,y}=wide; assign overflow=(~(a[3]^b[3]))&(a[3]^y[3]);
endmodule
module dl_blocks(input logic [3:0] data,input logic [1:0] sel,input logic [3:0] a,b,
 output wire mux,output wire [3:0] decoded,shifted,output logic [1:0] priority_code,output wire valid,lt,eq);
 assign mux=data[sel]; assign decoded=4'b0001<<sel; assign shifted=a<<sel;
 assign valid=|data;assign lt=a<b;assign eq=a==b;
 always_comb begin
   priority_code=2'd0;
   if(data[3])priority_code=2'd3;else if(data[2])priority_code=2'd2;else if(data[1])priority_code=2'd1;
 end
endmodule
module dl_alu(input logic [3:0] a,b,input logic [2:0] op,
 output logic [3:0] y,output logic carry,overflow,output wire zero,negative);
 logic [4:0] wide;
 always_comb begin
  y=4'b0;carry=1'b0;overflow=1'b0;wide=5'b0;
  case(op)
   3'd0:begin wide={1'b0,a}+{1'b0,b};{carry,y}=wide;overflow=(~(a[3]^b[3]))&(a[3]^y[3]);end
   3'd1:begin wide={1'b0,a}+{1'b0,~b}+5'd1;{carry,y}=wide;overflow=(a[3]^b[3])&(a[3]^y[3]);end
   3'd2:y=a&b;3'd3:y=a|b;3'd4:y=a^b;3'd5:y=a<<1;3'd6:y=a>>1;3'd7:y={3'b0,a<b};
   default:begin y=4'bxxxx;carry=1'bx;overflow=1'bx;end
  endcase
 end
 assign zero=(y==4'b0);assign negative=y[3];
endmodule
module dl_storage(input logic clk,rst,en,d,output logic latch_q,ff_q);
 always_latch if(en)latch_q=d;
 always_ff @(posedge clk)begin if(rst)ff_q<=1'b0;else if(en)ff_q<=d;end
endmodule
module dl_counter #(parameter integer MOD=10)(input logic clk,rst,en,d,
 output logic [3:0] count,shift,lfsr);
 initial if(MOD<2||MOD>16)$fatal(1,"MOD must be 2..16");
 always_ff @(posedge clk)begin
  if(rst)begin count<=0;shift<=0;lfsr<=1;end
  else if(en)begin count<=count==MOD-1?4'd0:count+4'd1;shift<={shift[2:0],d};lfsr<={lfsr[0]^lfsr[1],lfsr[3:1]};end
 end
endmodule
module dl_detector(input logic clk,rst,bit_in,output logic hit,output logic [1:0] state);
 logic [1:0] next;
 always_comb begin
  next=2'd0;
  case(state)
   0:next=bit_in?1:0;1:next=bit_in?1:2;2:next=bit_in?3:0;3:next=bit_in?1:2;
   default:next=0;
  endcase
 end
 always_ff @(posedge clk)begin if(rst)begin state<=0;hit<=0;end else begin state<=next;hit<=(state==3&&bit_in);end end
endmodule
module dl_memory(input logic clk,rst,we,input logic [1:0] wa,ra,input logic [7:0] wd,output wire [7:0] rd);
 logic [7:0] mem[0:3];integer k;
 always_ff @(posedge clk)begin if(rst)for(k=0;k<4;k=k+1)mem[k]<=0;else if(we)mem[wa]<=wd;end
 assign rd=mem[ra];
endmodule
module dl_elastic(input logic clk,rst,in_valid,out_ready,input logic [7:0] in_data,
 output wire in_ready,output logic out_valid,output logic [7:0] out_data);
 assign in_ready=~out_valid|out_ready;
 always_ff @(posedge clk)begin
  if(rst)begin out_valid<=0;out_data<=0;end
  else if(in_ready)begin out_valid<=in_valid;if(in_valid)out_data<=in_data;end
 end
endmodule
module dl_fifo(input logic clk,rst,push,pop,input logic [7:0] data,
 output wire [7:0] head,output wire empty,full,output logic [2:0] count);
 logic [7:0] mem[0:3];logic [1:0] wr,rd;
 wire take=pop&&!empty;wire put=push&&(!full||take);
 assign empty=(count==0);assign full=(count==4);assign head=empty?8'd0:mem[rd];
 always_ff @(posedge clk)begin
  if(rst)begin count<=0;wr<=0;rd<=0;end
  else begin
   if(put)begin mem[wr]<=data;wr<=wr+2'd1;end
   if(take)rd<=rd+2'd1;
   case({put,take})2'b10:count<=count+3'd1;2'b01:count<=count-3'd1;default:count<=count;endcase
  end
 end
endmodule
module dl_hazard(input wire a,b,c,output wire raw,safe);
 wire na,p,q,consensus;
 not #(3) inv(na,a);and #(1) g1(p,a,b);and #(1) g2(q,na,c);and #(1) g3(consensus,b,c);
 or #(1) g4(raw,p,q);or #(1) g5(safe,p,q,consensus);
endmodule
module dl_gcd(input logic clk,rst,in_valid,out_ready,input logic [7:0] a,b,
 output wire in_ready,out_valid,output logic [7:0] result,output logic [1:0] state,
 output logic [7:0] x,y);
 localparam IDLE=2'd0,RUN=2'd1,HOLD=2'd2;
 assign in_ready=(state==IDLE);assign out_valid=(state==HOLD);
 always_ff @(posedge clk)begin
  if(rst)begin state<=IDLE;x<=0;y<=0;result<=0;end
  else case(state)
   IDLE:if(in_valid)begin x<=a;y<=b;state<=RUN;end
   RUN:begin
    if(x==0)begin result<=y;state<=HOLD;end
    else if(y==0||x==y)begin result<=x;state<=HOLD;end
    else if(x>y)x<=x-y;else y<=y-x;
   end
   HOLD:if(out_ready)state<=IDLE;
   default:begin state<=IDLE;x<=0;y<=0;result<=0;end
  endcase
 end
endmodule
