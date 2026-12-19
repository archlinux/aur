"""Independent probability and moment checks for the installed implementation."""
import importlib.util
import sys
import numpy as np
from scipy import stats

if len(sys.argv)>1:
    spec=importlib.util.spec_from_file_location('original_truncnorm',sys.argv[1])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    before=module.integral(np.array([1.0]),np.array([[4.0]]),None,np.array([1.5]))
    expected=stats.norm.cdf(1.5,loc=1.0,scale=2.0)
    assert not np.isclose(before,expected,rtol=1e-8), (before,expected)
    print('BASELINE: upstream 0.0.2 incorrectly treats variance as standard deviation:',before,'expected',expected)
    sys.exit(0)

import truncnorm
for mu,sigma,lower,upper in [(1.,2.,None,1.5),(-0.5,1.7,-1.,None),(0.6,1.3,-0.8,2.1),(0.,1.,None,None)]:
    a=-np.inf if lower is None else (lower-mu)/sigma
    b=np.inf if upper is None else (upper-mu)/sigma
    moments=truncnorm.moments([mu],[[sigma*sigma]],None if lower is None else [lower],None if upper is None else [upper],4)
    probability=stats.norm.cdf(b)-stats.norm.cdf(a)
    np.testing.assert_allclose(moments[0],probability,rtol=1e-10,atol=1e-12)
    reference=stats.truncnorm(a,b,loc=mu,scale=sigma)
    for order in range(1,5):
        np.testing.assert_allclose(np.asarray(moments[order]).reshape(-1),[reference.moment(order)],rtol=2e-8,atol=1e-10)
moments=truncnorm.moments([0.,0.],np.eye(2),None,[0.,0.],2)
np.testing.assert_allclose(moments[0],0.25,atol=1e-10)
np.testing.assert_allclose(moments[1],[-np.sqrt(2/np.pi)]*2,atol=1e-9)
np.testing.assert_allclose(moments[2],[[1,2/np.pi],[2/np.pi,1]],atol=1e-9)
print('PASS: installed truncnorm matches independent univariate moments through order four and bivariate half-normal moments')
