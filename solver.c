
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){int N=argc>1?atoi(argv[1]):200000;int D=argc>2?atoi(argv[2]):1000;int EXTRA=200000;
int LIM=6000000;char*comp=calloc(LIM+1,1);int*pr=malloc((N+EXTRA+5)*sizeof(int));int pc=0;
for(int i=2;i<=LIM&&pc<N+EXTRA;i++){if(!comp[i]){pr[pc++]=i;if((long long)i*i<=LIM)for(long long j=1LL*i;j<=LIM;j+=i)comp[j]=1;}}
int M=N+EXTRA;int*res=malloc((M+1)*sizeof(int));
printf("d,max_k,argmax_n,sum_k,unresolved\n");
for(int d=1;d<=D;d++){res[0]=0;for(int i=0;i<M;i++){int v=res[i]+pr[i]%d;res[i+1]=v>=d?v-d:v;}
int*next=malloc(d*sizeof(int));for(int i=0;i<d;i++)next[i]=-1;
int maxk=0,arg=0,unres=0;long long sum=0;
for(int i=M;i>=0;i--){if(i<=N){int nx=next[res[i]];if(nx<0)unres++;else{int k=nx-i;sum+=k;if(k>maxk){maxk=k;arg=i;}}}next[res[i]]=i;}
printf("%d,%d,%d,%lld,%d\n",d,maxk,arg,sum,unres);free(next);}
return 0;}
