"""u14 吉尼係數與認知多樣性。"""
def gini(x):
    n=len(x); m=sum(x)/n
    return sum(abs(a-b) for a in x for b in x)/(2*n*n*m)
print("Q1 [10,20,30,40,100] Gini =", round(gini([10,20,30,40,100]),3))
print("Q2 [50]*5 Gini =", gini([50]*5), " [73,70,75,72,70] =", round(gini([73,70,75,72,70]),3), " [50,100,100,60,50] =", round(gini([50,100,100,60,50]),3))
print("Q3 同質團隊遺漏 =", 0.3, " 三位獨立專業遺漏 =", round(0.3**3,3))
print("Q4 九人各30一人90 Gini =", round(gini([30]*9+[90]),3))
