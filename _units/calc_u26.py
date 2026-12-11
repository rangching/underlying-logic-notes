"""u26 謙遜領導與從眾"""
from math import comb
from statistics import pstdev, mean
print("Q1 米爾格倫基準組", 26/40*100, "%")
p=0.7; n=11
m=sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(6,n+1))
print("Q2 11人獨立多數決 正確率 %", round(m*100,2), " 全員跟第一人", p*100)
A=[5,5,6,5,4]; B=[2,9,3,10,1]
print("Q3 平均", mean(A), mean(B), "標準差", round(pstdev(A),3), round(pstdev(B),3))
