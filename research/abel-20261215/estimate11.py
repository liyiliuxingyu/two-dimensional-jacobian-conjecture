"""Matrix sizes only. The signed series does not establish ranks."""
from math import prod

def forecast(weights, degrees, cap=128):
    count = [1]+[0]*cap
    for w in weights:
        for i in range(w,cap+1):
            count[i]+=count[i-w]
    signed = count.copy()
    for w in degrees:
        for i in reversed(range(w,cap+1)):
            signed[i]-=signed[i-w]
    def data(d):
        rows = sum(count[d-t] for t in degrees if d>=t)
        fresh = count[d]-count[d-weights[0]]
        return d, count[d], rows, fresh, signed[d], prod(1+d//w for w in weights).bit_length()
    return signed,data

print("fields: weight, columns, rows, fresh columns, signed coefficient, encoding bits")
print("A65 mod 41; with and without h")
for s in range(7,11):
    for tail in [[11,21],[21]]:
        w = [*range(11-s,10),*tail]
        h,data = forecast(w,range(21,41))
        print(s,w,[data(i) for i in range(21,106) if h[i]<0 and i%w[0]==0][:3])
        if s==10 and tail==[11,21]:
            assert data(89)[1]==3051464
            print("test weight",data(89))
print("G154b direct shape, no saturation or specialization")
for n in range(3,12):
    w = [*range(1,n-1),n]
    h,data = forecast(w,range(2*n,4*n-3))
    first = next(i for i in range(2*n,len(h)) if h[i]<=0)
    print(n,data(first))
