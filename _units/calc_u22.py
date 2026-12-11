"""u22 心流與審美主權"""
import math
print("Q1 挑戰12/技能6 =", 12/6)
n=math.log(10/4)/math.log(1.2)
print("Q2 里程碑 階數", n, "取整", math.ceil(n))
# 回音室
p=0.5
for i in range(10): p+=0.1*(1-p)
print("Q3 推薦同類比例", round(p,4))
# 技能增 20% 後仍在走廊 (0.8~1.25)? 
