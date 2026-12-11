"""u13 變異數、標準差、通勤風險。"""
import math
from statistics import NormalDist
A=[50,100,100,60,50]; B=[73,70,75,72,70]
def var(x):
    m=sum(x)/len(x); return sum((v-m)**2 for v in x)/len(x)
print("平均", sum(A)/5, sum(B)/5)
print("Q1 甲變異數 =", var(A), " 乙 =", var(B))
print("Q2 甲σ =", round(math.sqrt(var(A)),2), " 乙σ =", round(math.sqrt(var(B)),2))
sd=math.sqrt(var(A)); z=(110-72)/sd
print("Q3 開車>110分鐘 z =", round(z,3), " 機率% =", round((1-NormalDist().cdf(z))*100,2))
sdb=math.sqrt(var(B)); print("捷運 z =", round((110-72)/sdb,1))
print("P(>μ+1σ)% =", round((1-NormalDist().cdf(1))*100,2))
