// g++ -O3 -std=c++17 verify_A35_twelve.cpp -o verify12 && ./verify12
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using Perm = std::array<unsigned char, 12>;
using Word = std::vector<int>;
Perm mul(const Perm& p, const Perm& q) {
    Perm r{};
    for (unsigned i=0;i<r.size();++i) r[i]=p[q[i]];
    return r;
}
Perm inv(const Perm& p) {
    Perm r{};
    for (unsigned i=0;i<r.size();++i) r[p[i]]=i;
    return r;
}
bool braid3(const Perm& p,const Perm& q) {
    for(unsigned i=0;i<p.size();++i) if(p[q[p[i]]]!=q[p[q[i]]]) return false;
    return true;
}
bool commutes(const Perm& p,const Perm& q) {
    for(unsigned i=0;i<p.size();++i) if(p[q[i]]!=q[p[i]]) return false;
    return true;
}
bool braid5(const Perm& p,const Perm& q) {
    for(unsigned i=0;i<p.size();++i) if(p[q[p[q[p[i]]]]]!=q[p[q[p[q[i]]]]]) return false;
    return true;
}
long long factorial(int n) {long long f=1;while(n>1) f*=n--;return f;}
struct Search {
    Word lengths;
    Perm b{}, p{};
    std::vector<Perm> ds;
    std::uint64_t seen=0,pairs=0,triples=0,quads=0;
    std::uint64_t five=0;
    bool second=false;
    // Only invoked on involutions, so negative letters have the same action.
    bool holds(const std::array<Perm,6>& x, const Word& word) {
        for(int i=0;i<12;++i) {
            int y=i;
            for(auto j=word.rbegin();j!=word.rend();++j) y=x[abs(*j)-1][y];
            if(y!=i) return false;
        }
        return true;
    }
    void extend(const Perm& a,const Perm& c,const Perm& d) {
        if(b!=inv(b)) throw std::logic_error("unexpected non-involution survivor");
        static const Word r13={-6,-5,-4,-2,4,-6,-5,-4,2,4,5,6,-4,2,4,5}, r14={-6,-5,-4,-2,4,5,6,-5,-6,-5,-4,2,4,5,6,5};
        std::array<Perm,6> x{a,b,{},c,d,{}};
        for(auto& last:ds) {
            if(!commutes(last,a)) continue;
            x[5]=last;
            if(!holds(x,r13)||!holds(x,r14)) continue;
            ++five;

        }
    }
    void visit() {
        ++seen;
        if(!second) {if(commutes(p,b)) ds.push_back(p);return;}
        const Perm& c=p;
        if(c==b || !braid3(b,c)) return;
        ++pairs;
        Perm u=mul(inv(c),mul(b,c));
        Perm bc=mul(b,c), ibc=inv(bc);
        for(const Perm& d:ds) {
            if(!braid5(d,u)) continue;
            ++triples;
            Perm v=mul(inv(d),mul(u,d));
            for(const Perm& old:ds) {
                Perm a=mul(bc,mul(old,ibc));
                if(braid3(a,d) && commutes(a,v)) {++quads;extend(a,c,d);}
            }
        }
    }
    // Start each cycle at its minimum; equal-length cycles have increasing minima.
    void gen(unsigned j,int used,int start,int last,int remaining) {
        if(!remaining) {
            p[last]=start;
            int low=(j+1<lengths.size() && lengths[j+1]==lengths[j])?start+1:0;
            if(++j==lengths.size()) {visit();return;}
            for(int s=low;s<12;++s) if(!(used&(1<<s)))
                gen(j,used|(1<<s),s,s,lengths[j]-1);
        } else {
            for(int s=start+1;s<12;++s) if(!(used&(1<<s))) {
                p[last]=s;
                gen(j,used|(1<<s),start,s,remaining-1);
            }
        }
    }
    void sweep() {
        seen=0;
        for(int s=0;s<12;++s) gen(0,1<<s,s,s,lengths[0]-1);
    }
    void run() {
        std::array<int,13> counts{};
        int offset=0;
        for(int k:lengths) {
            ++counts[k];
            for(int i=0;i<k;++i) b[offset+i]=offset+(i+1)%k;
            offset+=k;
        }
        if(12-counts[1]<=6) return;
        bool abelian=counts[1]<=2;
        for(int k=2;k<=12;++k) if(counts[k]>1) abelian=false;
        if(abelian) return;
        long long cent=1;
        for(int k=1;k<=12;++k) for(int i=1;i<=counts[k];++i) cent*=i*k;
        sweep();
        if(seen*cent!=factorial(12)) throw std::logic_error("class size");
        second=true;
        sweep();
        if(seen*cent!=factorial(12)) throw std::logic_error("second class size");
        for(auto k:lengths) std::cout<<k<<',';
        std::cout<<" "<<seen<<" "<<ds.size()<<" "<<pairs<<" "<<triples<<" "<<quads<<" "<<five<<std::endl;
        if(five) throw std::logic_error("five-generator survivor");
    }
};
void partitions(Word& v,int left,int low) {
    if(!left) {Search s;s.lengths=v;s.run();return;}
    for(int k=low;k<=left;++k) {v.push_back(k);partitions(v,left-k,k);v.pop_back();}
}
int main() {Word v;partitions(v,12,1);}
