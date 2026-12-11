"""u06 存量流量、增強迴路、促銷延遲。"""
import math
print("Q1 浴缸溢出天數 =", (100-20)/(5-2), "->", math.ceil((100-20)/3))
print("Q2 用戶 10000 月增12% 12個月 =", round(10000*1.12**12))
base_rev=100*100; base_gp=100*40
new_rev=130*80; new_gp=130*(80-60)
print("Q3 營收", base_rev,"->",new_rev,"毛利",base_gp,"->",new_gp,"毛利減少",base_gp-new_gp)
