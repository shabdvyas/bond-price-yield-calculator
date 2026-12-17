# Bond Price and Yield Calculator
def bond_price(face,coupon_rate,ytm,years,freq=2):
    periods=int(years*freq);coupon=face*coupon_rate/freq;r=ytm/freq
    return sum(coupon/(1+r)**t for t in range(1,periods+1))+face/(1+r)**periods
def yield_to_maturity(face,coupon_rate,price,years,freq=2):
    lo,hi=-0.05,1.0
    for _ in range(100):
        mid=(lo+hi)/2
        if bond_price(face,coupon_rate,mid,years,freq)>price:lo=mid
        else:hi=mid
    return (lo+hi)/2
def duration(face,coupon_rate,ytm,years,freq=2):
    periods=int(years*freq);coupon=face*coupon_rate/freq;r=ytm/freq
    price=bond_price(face,coupon_rate,ytm,years,freq);weighted=0
    for t in range(1,periods+1):
        cf=coupon+(face if t==periods else 0)
        weighted+=(t/freq)*cf/(1+r)**t
    mac=weighted/price;return mac,mac/(1+r)
if __name__=="__main__":
    face,coupon,years=1000,0.07,10
    for ytm in (0.05,0.07,0.09):
        print(f"YTM {ytm:.0%}: price Rs {bond_price(face,coupon,ytm,years):.2f}")
    price=bond_price(face,coupon,0.08,years)
    print(f"At price {price:.2f}, YTM = {yield_to_maturity(face,coupon,price,years):.3%}")
    mac,mod=duration(face,coupon,0.08,years)
    print(f"Macaulay duration: {mac:.2f} years, modified: {mod:.2f}")
    print(f"Current yield: {face*coupon/price:.2%}")
