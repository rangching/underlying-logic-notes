"""u31 八道思維題綜合演練"""
sens=0.98; fpr=0.02; prev=0.005
post=sens*prev/(sens*prev+fpr*(1-prev))
print("Q1 後驗 %", round(post*100,2))
post10=sens*0.10/(sens*0.10+fpr*0.90)
print("   盛行率10% 後驗 %", round(post10*100,2))
def W(f,n=100,wins=60):
    return 100*((1+f)**wins)*((1-f)**(n-wins))
for f in (0.8,0.5,0.2,0.1):
    print("f",f,"W100 萬 =",W(f))
print("Q2 f=0.2", round(W(0.2),2))
# 費米
households=10_000_000/2.8; cars=households/2; ev=cars*0.4; pub=ev*0.4
per_day=pub/5; slots=per_day*0.5; guns=slots/8; stations=guns/10
print("Q3 快充槍", guns, "站", stations)
print("地理 1200/3 =", 1200/3)
# 等價轉換 1000 -> 1200
print("折扣", 1000/1200)
# 快慢指標：環長 L，快慢相對 1 步/輪，快追慢最多 L 輪
h=3_500_000; cars=h/2; ev=cars*0.4; pub=ev*0.4; guns=pub/5*0.5/8
print("Q3 (350萬戶) 快充槍", guns, "站", guns/10)
