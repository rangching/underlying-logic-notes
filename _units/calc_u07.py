"""u07 至少成功一次與均值回歸。"""
import math
P=lambda p,n:1-(1-p)**n
print("Q1 p=0.2 n=3 P =", round(P(0.2,3),3))
n95=math.log(0.05)/math.log(0.8); print("Q2 p=0.2 達95%需 n >=", n95, "->", math.ceil(n95))
n95b=math.log(0.05)/math.log(0.99); print("p=0.01 達95%需 n >=", n95b, "->", math.ceil(n95b))
mean=170; r=0.5; dad=190
print("Q3 子女期望身高 =", mean+r*(dad-mean))
