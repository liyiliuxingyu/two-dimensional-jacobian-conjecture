#include <stdlib.h>
#include <stdio.h>
#include <math.h>
#include <stdint.h>
#ifndef K
#define K 13
#endif
#if K < 5 || K % 4 != 1
#error K must be 1 modulo 4 and at least 5
#endif
#define N (3*K/2)
#define M (15*K/4+2)
static uint64_t state=9829845;
static inline double rnd(){state=state*6364136223846793005ull+1;return (int64_t)state*0x1p-63;}
static double eval(double*a,double f[N+2],double J[N+1][N+1]){
 double v[10][M+1]={{0}};
 for(int h=0;h<=9;h++)v[h][0]=1;
 for(int j=1;j<=M;j++){
  for(int h=2;h<=9;h++)for(int k=0;k<j;k++)v[h][j]+=v[h-1][j-k]*v[1][k];
  double z=((j<=N?a[j]:0)-v[6][j]-(j>=K?v[2][j-K]:0))/6;
  for(int h=1;h<=9;h++)v[h][j]+=z*h;
 }
 double tot=0;
 for(int j=1;j<=N+1;j++){
  int m=(9*K-1)/4+j;
  f[j]=v[9][m]+.6*v[5][m-K];
  if(j<=N){tot+=f[j]*f[j]; for(int i=1;i<=N;i++) J[j][i]=1.5*v[3][m-i];}
 }
 return tot;
}
static int solve(double A[N+1][N+1],double b[N+1]){
 for(int i=1;i<=N;i++){
  int p=i;for(int j=i+1;j<=N;j++) if(fabs(A[j][i])>fabs(A[p][i]))p=j;
  if(fabs(A[p][i])<1e-11)return 0;
  if(p!=i){
   double w=b[i];b[i]=b[p];b[p]=w;
   for(int j=i;j<=N;j++){w=A[i][j];A[i][j]=A[p][j];A[p][j]=w;}
  }
  for(int j=i+1;j<=N;j++){double t=A[j][i]/A[i][i];b[j]-=t*b[i]; for(int k=i+1;k<=N;k++)A[j][k]-=t*A[i][k];}
 }
 for(int i=N;i>=1;i--){for(int j=i+1;j<=N;j++)b[i]-=A[i][j]*b[j];b[i]/=A[i][i];}
 return 1;
}
int main(){
 double a[N+1],f[N+2],J[N+1][N+1];
 int hits=0;
 for(int it=0;it<120000;it++){
  double D=0.2+fabs(rnd())*1.2;
  for(int i=1;i<=N;i++)a[i]=D*rnd();
  for(int l=0;l<65;l++){
   double err=eval(a,f,J); if(err>1e10||!solve(J,f))break;
   double step=0;for(int i=1;i<=N;i++)step=fmax(step,fabs(f[i]));
   if(step<1e-7&&err<1e-21){
    if(fabs(a[1])>1e-3&&fabs(f[N+1])>1e-7){
     printf("%d %.12g",it,f[N+1]);for(int i=1;i<=N;i++)printf(" %.17g",a[i]);puts("");fflush(stdout);hits++;if(hits>=24)return 0;
    }
    break;
   }
   if(step>1000||!isfinite(step))break;
   double lambda=fmin(1.,1./step);
   if(l%3==1&&step>.1)lambda*=.7;
   for(int i=1;i<=N;i++)a[i]-=lambda*f[i];
  }
 }
}
