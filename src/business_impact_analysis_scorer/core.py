"""Core logic: Business Impact Analysis Scorer."""
REG={"high":20,"medium":10,"low":0}
def score_system(s):
    rto=float(s.get("rto_hours",72)); rpo=float(s.get("rpo_hours",24))
    if rto<0 or rpo<0: raise ValueError("RTO/RPO cannot be negative")
    score=0
    score+=30 if rto<=4 else 20 if rto<=24 else 10 if rto<=72 else 0
    score+=20 if rpo<=1 else 12 if rpo<=8 else 6 if rpo<=24 else 0
    rev=float(s.get("revenue_impact_per_hour",0))
    score+=30 if rev>=10000 else 20 if rev>=1000 else 10 if rev>=100 else 0
    score+=REG.get(str(s.get("regulatory_exposure","low")).lower(),0)
    score=min(100,score)
    tier=1 if score>=70 else 2 if score>=40 else 3
    return {"system":s.get("system",""),"impact_score":score,"tier":tier,
            "dr_strategy":"active-active / hot standby" if tier==1 else "warm standby, tested restore" if tier==2 else "backup and rebuild"}
def analyze(systems):
    rows=sorted((score_system(s) for s in systems),key=lambda r:-r["impact_score"])
    return {"total":len(rows),"tiers":{f"tier{t}":sum(1 for r in rows if r["tier"]==t) for t in (1,2,3)},"systems":rows}
