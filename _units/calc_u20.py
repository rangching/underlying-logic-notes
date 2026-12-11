"""u20 優先劣後與代理人槓桿"""
A=1000; senior=600; junior=A-senior; r_sen=0.05
# 情境：資產 +15%
gain=A*0.15
sen_pay=senior*r_sen; jun_gain=gain-sen_pay
print("Q1 劣後報酬率 %", jun_gain/junior*100, "優先拿", sen_pay, "劣後拿", jun_gain)
# 資產跌到多少劣後歸零：跌幅 = junior/A
print("Q2 資產跌幅使劣後歸零 %", junior/A*100)
# 資產 -10%
print("   資產跌10% 劣後報酬率 %", (-A*0.10)/junior*100)
tasks=100; err=0.05; loss=10
print("Q3 代理人期望損失", tasks*err*loss)
