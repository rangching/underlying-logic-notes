"""u16 條件機率與貝氏更新。"""
print("Q1 兩孩 至少一女 另一也女 =", round(1/3,3))
prior=0.02; plik=450/800; pev=10000/40000
print("Q2 更新倍率 =", plik/pev, " 後驗 % =", prior*plik/pev*100)
fc=[(0.8,1),(0.3,0),(0.6,1)]
print("Q3 Brier =", round(sum((f-o)**2 for f,o in fc)/len(fc),4))
print("分輪鏈 =", 0.5*0.4*0.5*0.6)
