# per-shipment contribution: 2 tubs every 2 months on subscription
def ship(price, cogs_tub, pick, post, fee_pct=0.0175, fee_fix=0.30):
    return price - 2*cogs_tub - pick - post - (price*fee_pct+fee_fix)
early = ship(72.25, 9, 5, 11.70)/2      # per subscriber per month
scale = ship(72.25, 6, 3.5, 9.0)/2
print("contribution per subscriber per month: early %.2f, at scale %.2f"%(early,scale))
fixed_small, fixed_big = 500, 4000   # monthly fixed costs
print("\nSteady state: subscribers needed for a target profit (holding size, replacing churn)")
print("target/yr | CAC | churn/mo | net per sub/mo | subs needed | revenue/yr")
for target in (100000,200000,400000):
  for cac,churn in ((40,.06),(40,.10),(70,.06),(70,.10),(90,.12)):
    net = scale - cac*churn
    if net<=0: print(target,cac,churn,"%.2f"%net,"never","-"); continue
    n=(target/12+fixed_big)/net
    print(target,cac,churn,"%.2f"%net,int(n),int(n*72.25*6))
# ramp simulation: monthly ad budget, cohort churn 45% after first shipment cycle? use month-1 retention then steady churn
def ramp(months, start_budget, reinvest, cac, first_drop, churn, cash0):
    subs=0; cash=cash0; low=cash0; budget=start_budget; rows=[]
    for m in range(1,months+1):
        contrib_ps = early if subs<500 else (early+scale)/2 if subs<1500 else scale
        fixed = fixed_small if subs<300 else 1500 if subs<1000 else fixed_big
        new = budget/cac
        profit = subs*contrib_ps + new*contrib_ps - budget - fixed
        cash += profit; low=min(low,cash)
        subs = subs*(1-churn) + new*(1-first_drop)
        rows.append((m,int(subs),int(budget),int(profit),int(cash)))
        budget = max(start_budget, budget + reinvest*max(profit,0)) if cash>0 else start_budget
    return rows, low
for name,args in (("base: CAC 40, 30% drop after first box, 7% churn",(36,1500,0.7,40,.30,.07,8000)),
                  ("tough: CAC 70, 40% drop, 10% churn",(36,1500,0.7,70,.40,.10,8000)),
                  ("bad: CAC 90, 45% drop, 12% churn",(36,1500,0.7,90,.45,.12,8000))):
    rows,low=ramp(*args); print("\n"+name+" | lowest cash %d"%low)
    for r in rows:
        if r[0] in (6,12,18,24,36): print(" month %d: subs %d, ad budget %d/mo, profit %d/mo, cash %d"%r)
