"""Independent numeric properties and boundary tests; HDL tests run separately."""
import math,unittest
from logic_core import *


class LogicTests(unittest.TestCase):
    def test_reject_bool_as_integer(self):
        for x in [True,1.0,float('nan'),float('inf'),'2']:
            with self.assertRaises(ValueError):unsigned(x,4)
    def test_width_bounds(self):
        for w in [0,33,True]:
            with self.assertRaises(ValueError):width_mask(w)
    def test_unsigned_no_silent_truncation(self):
        for x in [-1,16]:
            with self.assertRaises(ValueError):unsigned(x,4)
    def test_signed_roundtrip(self):
        for w in range(1,9):
            for code in range(1<<w):self.assertEqual(encode(decode(code,w),w),code)
    def test_signed_encoding_bounds(self):
        for n in [-9,8]:
            with self.assertRaises(ValueError):encode(n,4)
    def test_add_all_four_bit_carry_and_overflow(self):
        for a in range(16):
            for b in range(16):
                for c in range(2):
                    r=add(a,b,4,c);s=decode(a,4)+decode(b,4)+c
                    self.assertEqual(r['y']+16*r['carry'],a+b+c);self.assertEqual(r['overflow'],int(not -8<=s<=7))
    def test_subtract_all_four_bit_borrow_and_overflow(self):
        for a in range(16):
            for b in range(16):
                r=subtract(a,b);self.assertEqual(r['y'],(a-b)%16);self.assertEqual(r['borrow'],int(a<b));self.assertEqual(r['overflow'],int(not -8<=decode(a,4)-decode(b,4)<=7))
    def test_carry_not_signed_overflow(self):
        self.assertEqual((add(7,1)['carry'],add(7,1)['overflow']),(0,1));self.assertEqual((add(15,1)['carry'],add(15,1)['overflow']),(1,0))
    def test_alu_all_ops(self):
        for a in range(16):
            for b in range(16):
                for op in range(8):
                    r=alu(a,b,op);self.assertTrue(0<=r['y']<16);self.assertEqual(r['zero'],int(r['y']==0))
    def test_alu_invalid_op(self):
        with self.assertRaises(ValueError):alu(1,1,8)
    def test_gray_roundtrip(self):
        for n in range(256):self.assertEqual(ungray(gray(n,8),8),n)
    def test_gray_adjacent_single_bit(self):
        for n in range(15):self.assertEqual((gray(n)^gray(n+1)).bit_count(),1)
    def test_even_parity(self):
        for n in range(256):self.assertEqual((n.bit_count()+parity(n))%2,0)
    def test_parity_cannot_detect_two_bit_error(self):self.assertEqual(parity(0),parity(3))
    def test_four_state_dominance(self):
        for x in '01XZ':self.assertEqual(gate('and','0',x),'0');self.assertEqual(gate('or','1',x),'1')
    def test_unknown_not_and_xor(self):
        self.assertEqual(gate('not','Z'),'X');self.assertEqual(gate('xor','X','1'),'X')
    def test_unknown_mux_merging(self):
        self.assertEqual(mux4state('X','1','1'),'1');self.assertEqual(mux4state('X','1','0'),'X');self.assertEqual(mux4state('Z','Z','Z'),'Z')
    def test_bad_four_state(self):
        with self.assertRaises(ValueError):gate('and','x','1')
    def test_demorgan_four_state(self):
        for a in '01XZ':
            for b in '01XZ':self.assertEqual(gate('not',gate('and',a,b)),gate('or',gate('not',a),gate('not',b)))
    def test_minimize_constants(self):self.assertEqual(minimize([]),[]);self.assertEqual(minimize(range(8)),['---'])
    def test_minimize_single_literal(self):self.assertEqual(minimize([1,3,5,7]),['--1'])
    def test_minimize_all_three_variable_functions(self):
        for mask in range(256):
            on=[i for i in range(8) if mask>>i&1];cubes=minimize(on)
            for i in range(8):self.assertEqual(any(cube_matches(c,i) for c in cubes),bool(mask>>i&1))
    def test_dontcare_only_on_required_rows(self):
        cubes=minimize([1,3],[5,7]);self.assertEqual(cubes,['--1'])
    def test_dontcare_overlap_rejected(self):
        with self.assertRaises(ValueError):minimize([1],[1])
    def test_four_variable_wrap_group(self):self.assertEqual(minimize([0,2,8,10],variables=4),['-0-0'])
    def test_timing_example(self):r=timing();self.assertAlmostEqual(r['setup_slack_ns'],2.1);self.assertAlmostEqual(r['hold_slack_ns'],-.1)
    def test_slower_clock_does_not_fix_hold(self):self.assertEqual(timing(period=10)['hold_slack_ns'],timing(period=20)['hold_slack_ns'])
    def test_positive_skew_setup_help_hold_hurt(self):
        a=timing(skew=0);b=timing(skew=1);self.assertAlmostEqual(b['setup_slack_ns']-a['setup_slack_ns'],1);self.assertAlmostEqual(b['hold_slack_ns']-a['hold_slack_ns'],-1)
    def test_timing_invalid_bounds(self):
        for kwargs in [{'period':0},{'cq_min':2},{'comb_max':-1},{'skew':float('nan')},{'uncertainty':-.1}]:
            with self.assertRaises(ValueError):timing(**kwargs)
    def test_detector_overlap(self):self.assertEqual([r['edge'] for r in detector('1011011') if r['hit']],[4,7])
    def test_detector_exhaustive_short_streams(self):
        for n in range(256):
            s=format(n,'08b');self.assertEqual([r['edge'] for r in detector(s) if r['hit']],[i+1 for i in range(3,8) if s[i-3:i+1]=='1011'])
    def test_detector_rejects_nonbinary(self):
        with self.assertRaises(ValueError):detector('10X1')
    def test_lfsr_nonzero_period(self):
        for seed in range(1,16):self.assertEqual(set(lfsr4(seed)),set(range(1,16)))
    def test_lfsr_zero_rejected(self):
        with self.assertRaises(ValueError):lfsr4(0)
    def test_fifo_empty_no_fallthrough(self):
        q=FIFO();r=q.step(True,True,9);self.assertFalse(r['pop_accepted']);self.assertEqual(r['head'],9)
    def test_fifo_full_backpressure(self):
        q=FIFO(2);q.step(True,False,1);q.step(True,False,2);self.assertFalse(q.step(True,False,3)['push_accepted']);self.assertEqual(q.data,[1,2])
    def test_fifo_full_simultaneous_replacement(self):
        q=FIFO(2);q.step(True,False,1);q.step(True,False,2);r=q.step(True,True,3);self.assertEqual(r['popped'],1);self.assertEqual(q.data,[2,3])
    def test_fifo_ordering_long_sequence(self):
        q=FIFO();model=[]
        for i in range(1024):
            p=i%3!=0;c=i%4!=0;take=c and bool(model);put=p and (len(model)<4 or take);old=model.pop(0) if take else None
            if put:model.append(i%256)
            r=q.step(p,c,i%256);self.assertEqual((r['popped'],q.data),(old,model))
    def test_elastic_holds_under_stall(self):
        e=Elastic();e.step(True,7,False)
        for i in range(8):r=e.step(True,i,False);self.assertFalse(r['accepted']);self.assertEqual(r['out_data'],7)
    def test_elastic_replace_on_transfer(self):
        e=Elastic();e.step(True,7,False);r=e.step(True,8,True);self.assertEqual((r['consumed'],r['out_data'],r['out_valid']),(7,8,True))
    def test_elastic_no_phantom_output(self):self.assertIsNone(Elastic().step(False,0,True)['consumed'])
    def test_gcd_all_small_pairs(self):
        for a in range(32):
            for b in range(32):self.assertEqual(gcd_trace(a,b)[-1]['result'],math.gcd(a,b))
    def test_gcd_zero_and_maximum(self):
        for a,b in [(0,0),(0,255),(255,0),(255,1),(255,255)]:self.assertEqual(gcd_trace(a,b)[-1]['result'],math.gcd(a,b))
    def test_gcd_output_stable_during_stall(self):
        rows=gcd_trace(48,18,8);valid=[r for r in rows if r['out_valid']];self.assertEqual(len(valid),9);self.assertEqual({r['result'] for r in valid},{6})
    def test_gcd_bounds(self):
        with self.assertRaises(ValueError):gcd_trace(256,1)


if __name__=='__main__':unittest.main()
