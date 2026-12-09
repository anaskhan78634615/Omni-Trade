import math

def backtest(rows, fast=5, slow=20, capital=100000, allocation=20, stop=5, fee=0.1):
    if not 1 <= fast < slow <= 500 or not 0 < allocation <= 100 or not 0 < stop <= 100 or capital <= 0 or not 0 <= fee <= 10: raise ValueError('Invalid settings')
    if len(rows) <= slow or len(rows)>20000: raise ValueError('Invalid history length')
    cash=capital; qty=0; entry=0; peak=capital; dd=0; trades=[]; equity=[]; closes=[]; signal=False
    for i,r in enumerate(rows):
        p=float(r['close']); op=float(r['open'])
        if not all(math.isfinite(x) and x>0 for x in (p,op)): raise ValueError('Invalid price')
        if i>=slow:
            if qty and (not signal or op <= entry*(1-stop/100)):
                proceeds=qty*op*(1-fee/100); cash+=proceeds; trades.append({'date':r['date'],'side':'SELL','price':op,'quantity':qty,'pnl':round(proceeds-qty*entry*(1+fee/100),2)}); qty=0
            elif not qty and signal:
                qty=int(cash*allocation/100/(op*(1+fee/100))); entry=op; cash-=qty*op*(1+fee/100)
                if qty: trades.append({'date':r['date'],'side':'BUY','price':op,'quantity':qty})
        closes.append(p)
        if len(closes)>=slow: signal=sum(closes[-fast:])/fast > sum(closes[-slow:])/slow
        value=cash+qty*p; peak=max(peak,value); dd=max(dd,(peak-value)/peak*100); equity.append(round(value,2))
    return {'equity':equity,'trades':trades,'ending':equity[-1],'return':round((equity[-1]/capital-1)*100,2),'drawdown':round(dd,2),'cash':round(cash,2),'quantity':qty}
