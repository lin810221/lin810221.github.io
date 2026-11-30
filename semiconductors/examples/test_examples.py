"""Conservation, stable limits, independent analytic cases and grid convergence."""
import math
import unittest
from device_core import *


class DeviceModelsTests(unittest.TestCase):
    def test_exact_si_constants(self):self.assertEqual((Q,K,H,C),(1.602176634e-19,1.380649e-23,6.62607015e-34,299792458.))
    def test_thermal_voltage(self):self.assertAlmostEqual(thermal(),0.025851999786435535,14)
    def test_temperature_domain(self):
        for t in [0,-1,math.nan,math.inf]:
            with self.assertRaises(ValueError):thermal(t)
    def test_intrinsic_neutrality(self):self.assertEqual(neutrality(0),(NI,NI))
    def test_neutrality_mass_action(self):
        for net in [-1e25,-1e22,-1e16,0,1e16,1e22,1e25]:
            n,p=neutrality(net);self.assertAlmostEqual(n*p/NI**2,1,14)
    def test_neutrality_charge(self):
        for d in [-1e25,-1e20,1e20,1e25]:
            n,p=neutrality(d);self.assertAlmostEqual((n-p)/d,1,14)
    def test_minority_stability(self):self.assertGreater(neutrality(-1e30)[0],0)
    def test_fermi_symmetry(self):
        for e in [0,.01,1,100]:self.assertAlmostEqual(fermi(e)+fermi(-e),1)
    def test_fermi_at_ef(self):self.assertEqual(fermi(.3,.3),.5)
    def test_diode_zero(self):self.assertEqual(diode(0),0)
    def test_diode_small_argument(self):self.assertAlmostEqual(diode(1e-12)/(1e-8*1e-12/thermal()),1,9)
    def test_diode_reverse(self):self.assertAlmostEqual(diode(-1),-1e-8,18)
    def test_diode_domains(self):
        for v in [math.inf,math.nan,100]:
            with self.assertRaises(ValueError):diode(v)
    def test_pn_charge_neutral(self):
        r=depletion();self.assertAlmostEqual(1e22*r['xp']/(1e23*r['xn']),1)
    def test_pn_area_under_field(self):
        r=depletion();self.assertAlmostEqual(.5*r['width']*r['emax']/r['barrier'],1)
    def test_pn_bias_scaling(self):
        a,b=depletion(bias=0),depletion(bias=-3);self.assertAlmostEqual((b['width']/a['width'])**2,b['barrier']/a['barrier'])
    def test_pn_capacitance(self):
        r=depletion();self.assertAlmostEqual(r['capacitance']*r['width']/EPS_SI,1)
    def test_pn_domains(self):
        for args in [dict(na=0),dict(nd=NI),dict(bias=2)]:
            with self.assertRaises(ValueError):depletion(**args)
    def test_mos_body_effect(self):self.assertGreater(mos_threshold(vsb=1)['threshold'],mos_threshold()['threshold'])
    def test_mos_threshold_thickness(self):self.assertGreater(mos_threshold(tox=20e-9)['threshold'],mos_threshold(tox=5e-9)['threshold'])
    def test_mos_zero_charge(self):self.assertEqual(mos_charge(0),0)
    def test_mos_charge_sign(self):self.assertLess(mos_charge(.5),0);self.assertGreater(mos_charge(-.2),0)
    def test_mos_flat_band(self):self.assertAlmostEqual(mos_surface(.2,vfb=.2)['psi'],0,12)
    def test_mos_surface_balance(self):
        cox=3.9*EPS0/10e-9
        for vg in [-1,-.1,.1,.8,2]:
            r=mos_surface(vg);self.assertAlmostEqual(r['psi']-r['charge']/cox,vg,11)
    def test_mos_small_signal_charge(self):
        debye=math.sqrt(EPS_SI*K*300/(Q*Q*(1e22+NI**2/1e22)))
        self.assertAlmostEqual((-mos_charge(1e-8)/1e-8)/(EPS_SI/debye),1,6)
    def test_mos_quasistatic_monotone(self):
        values=[mos_surface(v)['psi'] for v in [-1,0,.5,1,2]];self.assertEqual(values,sorted(values))
    def test_mosfet_cutoff(self):self.assertEqual(mos_current(.4,1),0)
    def test_mosfet_region_continuity(self):self.assertAlmostEqual(mos_current(1.7,1-1e-8),mos_current(1.7,1+1e-8),14)
    def test_mosfet_saturation(self):self.assertEqual(mos_current(1.7,1),mos_current(1.7,2))
    def test_mosfet_zero_drain(self):self.assertEqual(mos_current(2,0),0)
    def test_bernoulli_identity(self):
        for x in [-40,-1,-1e-9,0,1e-9,1,40]:self.assertAlmostEqual(bernoulli(-x)-bernoulli(x),x,11)
    def test_bernoulli_large(self):self.assertEqual(bernoulli(800),0);self.assertEqual(bernoulli(-800),800)
    def test_tridiagonal_known(self):
        for value in tridiagonal([-1,-1],[2,2,2],[-1,-1],[1,0,1]):self.assertAlmostEqual(value,1,14)
    def test_poisson_domains(self):
        for args in [dict(nodes=32),dict(nodes=100),dict(half_length=1e-9),dict(na=1e26)]:
            with self.assertRaises(ValueError):solve_pn(**args)
    def test_poisson_failure_is_explicit(self):
        with self.assertRaises(RuntimeError):solve_pn(max_iterations=1,tolerance=1e-16)


class PoissonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.sol=solve_pn();cls.fine=solve_pn(1025)
    def test_residual(self):self.assertLess(self.sol.residual,2e-10)
    def test_gauss_conservation(self):self.assertLess(self.sol.diagnostics()['gauss_error'],1e-8)
    def test_mass_action(self):self.assertLess(self.sol.diagnostics()['mass_action_error'],1e-14)
    def test_potential_monotone(self):self.assertTrue(all(b>=a-1e-11 for a,b in zip(self.sol.psi,self.sol.psi[1:])))
    def test_negative_field(self):self.assertLess(min(self.sol.field_edges),-1e5);self.assertLess(max(self.sol.field_edges),.01)
    def test_neutral_contacts(self):
        for i in [0,-1]:self.assertLess(abs((self.sol.holes[i]-self.sol.electrons[i]+self.sol.doping[i])/self.sol.doping[i]),1e-12)
    def test_built_in_matches_analytic(self):self.assertAlmostEqual(self.sol.diagnostics()['built_in'],depletion()['vbi'],10)
    def test_interface_cell_average(self):self.assertEqual(self.sol.doping[len(self.sol.x)//2],(1e23-1e22)/2)
    def test_grid_refinement(self):
        coarse=solve_pn(257)
        err0=max(abs(v-self.fine.psi[4*i]) for i,v in enumerate(coarse.psi))
        err1=max(abs(v-self.fine.psi[2*i]) for i,v in enumerate(self.sol.psi))
        self.assertLess(err1,err0/2)
    def test_peak_field_consistent_with_approximation(self):self.assertLess(abs(self.fine.diagnostics()['peak_field']/depletion()['emax']-1),.2)
    def test_symmetric_doping_antisymmetry(self):
        s=solve_pn(257,na=1e22,nd=1e22)
        self.assertLess(max(abs(a+b) for a,b in zip(s.psi,reversed(s.psi))),1e-10)
    def test_equilibrium_sg_flux(self):
        # SG electron flux cancels for n_R=n_L*exp(u_R-u_L).
        s=self.sol
        for i in range(len(s.x)-1):
            du=(s.psi[i+1]-s.psi[i])/s.vt
            a=s.electrons[i+1]*bernoulli(du);b=s.electrons[i]*bernoulli(-du)
            self.assertLess(abs(a-b)/max(a,b),1e-13)


if __name__=='__main__':unittest.main()
