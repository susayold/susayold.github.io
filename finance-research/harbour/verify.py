from model import *
assert risk.shape==(6561,8)
assert len(flows)==91 and len(X)==58
assert np.allclose([score(0,0)[0],score(.65,.75)[0]],[1796.840078,1829.117191],rtol=0,atol=1e-5)
assert np.allclose(path()[:,1].min(),-145.8998567321)
assert np.allclose(path()[:,4].max(),1664.664258376)
assert np.allclose([path(n)[:,6].max() for n in cases],[0,708.38629,0,1778.82306,0,3922.87327],atol=.0001)
for n in cases:
 for line in [False,True]:
  a=funding(n,line)
  def gap(v):
   d=path(n,limit=1900+v if line else 1900,extra=0 if line else v)
   return d[:,[2,6]].max()
  assert gap(a)<1e-5 and (a<1e-5 or gap(a-.01)>1e-5)
u=U*1e6/usd
safe=grid[:,0]<=min(1-.35*week[:,5]*fuel/u)-.05
assert np.allclose(grid[best(risk[:,0],safe&(risk[:,4]<=35))],[.5,.73])
print('PASS')
