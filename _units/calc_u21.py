"""u21 四象限與獎勵預測誤差"""
awake=16*7
print("Q1 第二+第四象限占比 %", (50+20)/awake*100, "清醒", awake)
# Rescorla-Wagner
alpha=0.3; V=0.0
for i in range(10):
    d=5-V; V+=alpha*d
print("Q2 固定獎勵5 十次後 V =", round(V,3))
print("   預期8 得5 的預測誤差", 5-8, " 預期5 得8", 8-5)
# 隨機獎勵: 50% 得 10 否則 0, V 已到 5
import itertools
mae=0.5*abs(10-5)+0.5*abs(0-5)
print("Q3 隨機獎勵 平均|δ| =", mae)
