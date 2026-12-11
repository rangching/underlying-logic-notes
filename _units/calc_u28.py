"""u28 重複賽局與以牙還牙"""
T,R,P,S=5,3,1,0
def pay(a,b):
    return {('C','C'):(R,R),('C','D'):(S,T),('D','C'):(T,S),('D','D'):(P,P)}[(a,b)]
def tft(hist_me,hist_op): return 'C' if not hist_op else hist_op[-1]
def alld(hm,ho): return 'D'
def gtft(hm,ho):
    # 容忍單次背叛：只有對方連續兩次背叛才報復
    if len(ho)<2: return 'C'
    return 'D' if ho[-1]=='D' and ho[-2]=='D' else 'C'
def play(sa,sb,n=10,err=None):
    ha,hb=[],[];sa_s=sb_s=0
    for r in range(n):
        a=sa(ha,hb); b=sb(hb,ha)
        if err and err==(r,'A'): a='D'
        pa,pb=pay(a,b); sa_s+=pa; sb_s+=pb; ha.append(a); hb.append(b)
    return sa_s,sb_s
print("TFT vs TFT", play(tft,tft))
print("Q1 TFT vs AllD", play(tft,alld))
print("Q2 grim trigger 最低折現因子", (T-R)/(T-P))
print("噪音 TFT/TFT (第3輪A誤背叛)", play(tft,tft,10,(2,'A')))
print("Q3 噪音 GTFT/GTFT", play(gtft,gtft,10,(2,'A')))
a=play(tft,tft,10,(2,'A'))[0]; b=play(gtft,gtft,10,(2,'A'))[0]
print("Q3 A得分差", b-a, a, b)
print("Q3 雙方合計差", sum(play(gtft,gtft,10,(2,"A")))-sum(play(tft,tft,10,(2,"A"))))
