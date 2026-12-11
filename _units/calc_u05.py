"""u05 倖存者偏差與羅斯比數（示意數值）。"""
import math
Om=7.292e-5
def Ro(U,L,lat): return U/(2*Om*math.sin(math.radians(lat))*L)
# 倖存者偏差：每部位各被擊中 100 架
eng=100*(1-0.60); wing=100*(1-0.10)
print("Q1 返航引擎中彈 =", eng, " 機翼中彈 =", wing, " 機翼/引擎 =", wing/eng)
print("Q2 臉盆 Ro (U=0.05,L=0.15,25N) =", round(Ro(0.05,0.15,25)))
print("Q3 靜置水槽 Ro (U=2e-5,L=1,42N) =", round(Ro(2e-5,1,42),3))
