import unittest

from backtest import Action, Bar, Costs, Session, fill, metrics, quote_fill, replay
from point_in_time import asof, make_database
from replaybench import experiment, select_schedule, synthetic_market


class ExecutionTests(unittest.TestCase):
    def test_fee_and_direction(self):
        bar=Bar(10000,10000,1000)
        buy,fee=quote_fill(bar,100,'buy',Costs())
        sell,_=quote_fill(bar,100,'sell',Costs())
        self.assertEqual((buy,sell,fee),(10014,9986,501))

    def test_volume_cap(self):
        fill_qty,_,_,status=fill(Bar(100,100,50),20,10000,0,Costs(0,0,0,2000))
        self.assertEqual((fill_qty,status),(10,'partial'))

    def test_buy_cash_accounts_for_fee(self):
        self.assertEqual(fill(Bar(100,100,50),10,1000,0,Costs(100,0,0,10000)),(9,100,9,'partial'))

    def test_sell_cannot_short(self):
        self.assertEqual(fill(Bar(100,100,50),-10,0,3,Costs(0,0,0,10000)),(-3,100,0,'partial'))

    def test_halt_and_zero_liquidity(self):
        self.assertEqual(fill(None,20,10000,0,Costs())[-1],'no_auction')
        self.assertEqual(fill(Bar(100,100,0),20,10000,0,Costs())[-1],'participation')

    def test_reject_invalid_inputs(self):
        with self.assertRaises(ValueError):Costs(participation_bp=10001)
        with self.assertRaises(ValueError):quote_fill(Bar(100,100,50),51,'buy',Costs())


def sessions(*rows):
    return [Session(str(i),bars,tuple(bars),actions) for i,(bars,actions) in enumerate(rows)]


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.zero=Costs(0,0,0,10000)

    def test_signal_at_close_fills_next_auction(self):
        data=sessions(({'A':Bar(50,100,500)},()),({'A':Bar(110,105,500)},()))
        result=replay(data,strategy='equal',initial_cash=1000,costs=self.zero)
        self.assertEqual(result['daily'][0]['nav'],1000)
        order=result['orders'][0]
        self.assertEqual((order['decision_step'],order['step'],order['filled'],order['fill_price']),(0,1,9,110))
        self.assertEqual(result['daily'][1]['nav'],955)

    def test_halted_order_expires_and_existing_position_marks_stale(self):
        data=sessions(({'A':Bar(100,100,500)},()),({'A':Bar(150,110,500)},()),({},()),({'A':Bar(112,120,500)},()))
        result=replay(data,strategy='equal',initial_cash=2000,costs=self.zero,rebalance=1)
        self.assertEqual(result['orders'][1]['status'],'no_auction')
        self.assertEqual(result['daily'][2]['stale_positions'],1)
        self.assertEqual(result['daily'][1]['nav'],result['daily'][2]['nav'])

    def test_split_adjusts_units_preserving_value(self):
        data=sessions(({'A':Bar(100,100,500)},()),({'A':Bar(100,100,500)},()),({'A':Bar(50,50,500)},(Action('A','split',2),)))
        result=replay(data,strategy='equal',initial_cash=1000,costs=self.zero)
        self.assertEqual(result['actions'][0]['shares_after'],18)
        self.assertEqual(result['daily'][2]['nav'],1000)

    def test_split_cancels_old_order_units(self):
        data=sessions(({'A':Bar(100,100,500)},()),({'A':Bar(50,50,500)},(Action('A','split',2),)))
        result=replay(data,strategy='equal',initial_cash=1000,costs=self.zero)
        order=result['orders'][0]
        self.assertEqual((order['status'],order['expired'],order['filled']),('corporate_action',9,0))

    def test_dividend_and_delisting_recovery(self):
        data=sessions(({'A':Bar(100,100,500)},()),({'A':Bar(100,100,500)},()),
                      ({'A':Bar(95,95,500)},(Action('A','dividend',5),)),({},(Action('A','delist',20),)))
        result=replay(data,strategy='equal',initial_cash=1000,costs=self.zero)
        self.assertEqual(result['daily'][2]['nav'],1000)
        self.assertEqual(result['daily'][3]['cash'],325)
        self.assertEqual(result['daily'][3]['market_value'],0)

    def test_terminal_no_phantom_trade(self):
        result=replay(sessions(({'A':Bar(100,100,500)},())),strategy='equal')
        self.assertEqual(result['orders'],[])
        self.assertEqual(result['decisions'],[])

    def test_cash_only_has_undefined_sharpe(self):
        result=replay(sessions(({'A':Bar(100,100,500)},())),strategy='equal')
        self.assertIsNone(metrics(result,2_000_000)['sharpe_zero_cash'])


class ResearchTests(unittest.TestCase):
    def test_sql_asof_excludes_future_revisions(self):
        with make_database() as db:
            self.assertIsNone(asof(db,'A','2026-01-05T21:00:00Z'))
            self.assertEqual(asof(db,'A','2026-01-05T22:00:00Z')[-1],100)
            self.assertEqual(asof(db,'A','2026-01-07T20:00:00Z')[-1],108)
            self.assertEqual(asof(db,'A','2026-01-08T20:00:00Z')[-1],105)

    def test_walk_forward_ignores_target_window(self):
        data=synthetic_market()
        full,_=select_schedule(data)
        past,_=select_schedule(data[:41])
        self.assertEqual(full[40],past[40])
        _,trials=select_schedule(data)
        for row in trials:self.assertEqual(row['train_end'],row['decision_start']-1)

    def test_future_bar_change_does_not_change_orders_at_previous_close(self):
        data=synthetic_market()
        first=replay(data,start=40,end=50)
        changed=list(data)
        s=data[45]
        changed[45]=Session(s.date,{k:Bar(b.open*2,b.close*2,b.auction_volume) for k,b in s.bars.items()},s.universe,s.actions)
        second=replay(changed,start=40,end=50)
        self.assertEqual([r for r in first['decisions'] if r['step']<45],[r for r in second['decisions'] if r['step']<45])

    def test_full_replay_invariants(self):
        tables,summary=experiment()
        self.assertEqual((len(tables['daily']),len(tables['trials'])),(320,12))
        self.assertEqual(len(summary['models']),4)
        for row in tables['daily']:
            self.assertEqual(row['cash'],row['cash_open']+row['action_cash']+row['trade_cash'])
            self.assertEqual(row['nav'],row['cash']+row['market_value'])
            self.assertGreaterEqual(row['cash'],0)
        for row in tables['orders']:
            self.assertEqual(row['step'],row['decision_step']+1)
            self.assertEqual(row['requested'],row['filled']+row['expired'])
            self.assertGreaterEqual(row['slippage'],0)
            self.assertEqual(row['cash_delta'],-row['filled']*row['fill_price']-row['fee'])
            limit=500 if row['scenario']=='low_capacity' else 1500
            self.assertLessEqual(abs(row['filled']),row['volume']*limit//10000)
        self.assertEqual(summary['models']['no_cost']['fees'],0)


if __name__=='__main__':unittest.main()
