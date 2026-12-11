"""u29 價值、定價、KPI、合夥"""
import math
print("Q1 創新利潤 萬", (3-1)*500000/10000)
best=max((4*math.sqrt(a)+6*math.sqrt(10-a),a) for a in [i/1000 for i in range(0,10001)])
allA=4*math.sqrt(10)
print("最優", best, "全押A", allA, "Q2 損失", round(best[0]-allA,2))
annual=96; loss=annual*0.5; win=annual*5
p=loss/(win-loss+loss)
print("Q3 成功時淨", win-loss, "失敗損失", loss, "損益兩平機率 %", p*100)
