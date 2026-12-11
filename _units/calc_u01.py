"""u01 三種對錯觀：社會總成本。"""
C1=3000; P1=0.001; L=2_000_000
tsc_a=C1+P1*L
print("Q1 管理者鎖門 TSC =", tsc_a)
tsc_b=10000*30+0.005*L
print("Q2 路人自我警戒 TSC =", tsc_b, " 差距", tsc_b-tsc_a)
print("Q3 擋板 vs 農損 淨省 =", 500_000-120_000)
sites=500
red=sites*(0.02-0.001)*L
print("Q4 預期損失減少 =", red, " 防範成本", sites*C1, " 淨益", red-sites*C1)
print("Q5 損失 5,000,000 機率 1% 的期望損失 =", 0.01*5_000_000)
