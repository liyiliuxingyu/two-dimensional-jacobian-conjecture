/* F_37 row operations. Compile with AVX512F/BW/VNNI, see lift8.py. */
#include <stdint.h>
#include <string.h>
#include <immintrin.h>
#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API
#endif
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef __m512i V;

/* For 0 <= a <= 37*37*1024. Both products fit in 32 bits.
   floor(a*1771/65536) underestimates floor(a/37) by at most 6.
   7085*37=2^18+1, so the second quotient is exact for the remainder. */
static inline __m128i mod37(V a) {
    V p=_mm512_set1_epi32(37);
    V q=_mm512_srli_epi32(_mm512_mullo_epi32(a,_mm512_set1_epi32(1771)),16);
    a=_mm512_sub_epi32(a,_mm512_mullo_epi32(p,q));
    q=_mm512_srli_epi32(_mm512_mullo_epi32(a,_mm512_set1_epi32(7085)),18);
    return _mm512_cvtepi32_epi8(_mm512_sub_epi32(a,_mm512_mullo_epi32(p,q)));
}

/* A[m,k], packed B[n/32,k/4,32,4]. Add A B to D if add != 0.
   D, A are row major, with strides ds and as. */
API void update(u8 *D, int ds, const u8 *A, int as, const u8 *B,
                int m, int n, int k, int add) {
    for (int j=0;j<n;j+=32) {
        for (int i=0;i<m;i+=10) {
            V z[10][2];
            const int full=m-i>=10;
            #pragma clang loop unroll(full)
            for(int r=0;r<10;r++) {
                z[r][0]=z[r][1]=_mm512_setzero_si512();
            }
            const u8 *b=B+(u64)j*k;
            const u8 *a=A+(u64)i*as;
            if (full) {
                for(int h=0;h<k;h+=4,b+=128) {
                    V v=_mm512_loadu_si512(b),w=_mm512_loadu_si512(b+64);
                    #pragma clang loop unroll(full)
                    for(int r=0;r<10;r++) {
                        int x;
                        memcpy(&x,a+(u64)r*as+h,4);
                        V t=_mm512_set1_epi32(x);
                        z[r][0]=_mm512_dpbusd_epi32(z[r][0],t,v);
                        z[r][1]=_mm512_dpbusd_epi32(z[r][1],t,w);
                    }
                }
            } else {
                for(int h=0;h<k;h+=4,b+=128) {
                    V v=_mm512_loadu_si512(b),w=_mm512_loadu_si512(b+64);
                    for(int r=0;r<m-i;r++) {
                        int x;
                        memcpy(&x,a+(u64)r*as+h,4);
                        V t=_mm512_set1_epi32(x);
                        z[r][0]=_mm512_dpbusd_epi32(z[r][0],t,v);
                        z[r][1]=_mm512_dpbusd_epi32(z[r][1],t,w);
                    }
                }
            }
            for(int r=0;r<10 && i+r<m;r++) {
                u8 *d=D+((u64)i+r)*ds+j;
                for(int v=0;v<2;v++) {
                    V t=z[r][v];
                    if (add) t=_mm512_add_epi32(t,_mm512_cvtepu8_epi32(
                                _mm_loadu_si128((__m128i*)(d+16*v))));
                    _mm_storeu_si128((__m128i*)(d+16*v),mod37(t));
                }
            }
        }
    }
}

/* Find independent rows in a vertical panel, using at most k pivots.
   inv is a k by k buffer; its top left r-square is the minor inverse. */
API int panel(const u8 *A,int stride,int m,int k,int *rows,int *cols,
              u8 *inv,u8 *tmp,u32 *w) {
    int r=0;
    for (int i=0;i<m && r<k;i++) {
        const u8 *a=A+(u64)i*stride;
        int zero=1;
        for (int j=0;j<k;j++) zero &= a[j]==0;
        if (zero) continue;
        for (int j=0;j<k;j++) w[j]=a[j];
        memset(w+k,0,4*k);
        w[k+r]=1;
        for(int t=0;t<r;t++) {
            u32 f=w[cols[t]]%37;
            if (!f) continue;
            f=37-f;
            u8 *u=tmp+2*k*t;
            for(int j=0;j<2*k;j++) w[j]+=f*u[j];
        }
        int c=0;
        while(c<k && w[c]%37==0) c++;
        if (c==k) continue;
        u32 f=1;
        while((f*(w[c]%37))%37 != 1) f++;
        u8 *u=tmp+2*k*r;
        for(int j=0;j<2*k;j++) u[j]=(w[j]*f)%37;
        cols[r]=c;
        rows[r++]=i;
    }
    for(int t=r-1;t>=0;t--) {
        u8 *u=tmp+2*k*t;
        for(int j=0;j<r;j++) w[j]=u[k+j];
        for(int i=t+1;i<r;i++) {
            u32 f=u[cols[i]];
            if (!f) continue;
            f=37-f;
            for(int j=0;j<r;j++) w[j]+=f*inv[i*k+j];
        }
        for(int j=0;j<r;j++) inv[t*k+j]=w[j]%37;
    }
    return r;
}

/* Each nonzero term in a new row touches either a fresh column (id>=0)
   or an expression in earlier free columns (id=-1-index). */
API void expand(u8 *out,int stride,int off,const u8 *Z,int zs,const int *length,
                const int *idx,const u8 *coef,int m,int terms,u32 *w) {
    for (int i=0;i<m;i++,out+=stride,idx+=terms) {
        int limit=0;
        for(int j=0;j<terms;j++) {
            int id=idx[j];
            if (id>=0) out[id]=coef[j];
            else if (length[-1-id]>limit) limit=length[-1-id];
        }
        memset(w,0,4*limit);
        for(int j=0;j<terms;j++) {
            int id=-1-idx[j];
            if(id<0) continue;
            u32 f=coef[j];
            const u8 *u=Z+(u64)id*zs;
            for(int k=0;k<length[id];k++) w[k]+=f*u[k];
        }
        for(int j=0;j<limit;j++) out[off+j]=w[j]%37;
    }
}
