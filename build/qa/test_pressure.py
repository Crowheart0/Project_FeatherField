from qa.device import pressure
from run import ROOT
for n in [33,36]:
 try:print(n,pressure(ROOT/'build/qa'/('check'+str(n)),n))
 except Exception as e:print(n,str(e)[-700:])
