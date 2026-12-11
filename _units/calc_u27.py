"""u27 賽局：收益矩陣、占優策略、納許均衡"""
import itertools
def pure_ne(M):
    rows=len(M); cols=len(M[0]); res=[]
    for i in range(rows):
        for j in range(cols):
            a,b=M[i][j]
            if all(M[k][j][0]<=a for k in range(rows)) and all(M[i][l][1]<=b for l in range(cols)):
                res.append((i,j,M[i][j]))
    return res
subsidy=[[(5,5),(15,0)],[(0,15),(10,10)]]
print("補貼戰 NE", pure_ne(subsidy), "合作", subsidy[1][1])
ne=pure_ne(subsidy)[0][2]
print("Q1 合作比NE多賺總和", sum(subsidy[1][1])-sum(ne))
pig=[[(5,1),(4,4)],[(9,-1),(0,0)]]
print("智豬 NE", pure_ne(pig))
ne=pure_ne(pig)[0][2]
print("Q2 智豬NE 總收益", sum(ne), "大豬", ne[0], "小豬", ne[1])
# 膽小鬼 混合均衡
# A swerves: -10(1-q) ; straight: 10q-100(1-q)
q=(100-10)/100  # q = prob B swerves
print("Q3 B轉向機率", q, "硬撐機率", 1-q, "雙方同時硬撐", round((1-q)**2*100,3),"%")
chick=[[(0,0),(-10,10)],[(10,-10),(-100,-100)]]
print("chicken pure NE", pure_ne(chick))
