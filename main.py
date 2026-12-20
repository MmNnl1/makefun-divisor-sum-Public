import sys,os,glob,random,math
random.seed(42)
def is_probable_prime(n):
    if n<2:return False
    small=[2,3,5,7,11,13,17,19,23,29,31,37]
    for p in small:
        if n%p==0:return n==p
    d=n-1;r=0
    while d%2==0:d//=2;r+=1
    # deterministic for <3.3e24
    for a in [2,3,5,7,11,13,17]:
        if a>=n:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def pollard(n):
    if n%2==0:return 2
    if n%3==0:return 3
    while True:
        c=random.randrange(1,n);x=random.randrange(n);y=x;d=1
        while d==1:
            x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(abs(x-y),n)
        if d!=n:return d
def factor(n,out):
    if n==1:return
    if is_probable_prime(n):out.append(n);return
    d=pollard(n);factor(d,out);factor(n//d,out)
def sigma(n):
    if n==1:return 1
    f=[];factor(n,f);f.sort();res=1;i=0
    while i<len(f):
        j=i
        while j<len(f) and f[j]==f[i]:j+=1
        e=j-i;p=f[i];res*=(pow(p,e+1)-1)//(p-1);i=j
    return res
def solve(data):
    nums=list(map(int,data.split()))
    if not nums:return ''
    n=nums[0];xs=nums[1:1+n]
    return '\n'.join(str(sigma(x)) for x in xs)+('\n' if xs else '')
def main():
    inp=sorted(glob.glob('/input/*.in'))
    if inp:
        os.makedirs('/output',exist_ok=True)
        for path in inp:
            base=os.path.splitext(os.path.basename(path))[0]
            with open(path) as f:data=f.read()
            with open(f'/output/{base}.out','w') as f:f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.read()))
if __name__=='__main__':main()
