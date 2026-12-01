#include <stdio.h>

int min(int t[]){
    int ind=0;
    int m=1000000;
    for(int i=0;i<1000;i++){ if(t[i]>0 && t[i]<m){ ind=i; m=t[i]; } }
    t[ind]=0; return ind;
}

int max(int t[]){
    int ind=0;
    int m=0;
    for(int i=0;i<1000;i++){ if(t[i]>m){ ind=i; m=t[i]; } }
    t[ind]=0; return ind;
}

int main(void){
    FILE* f=fopen("data/input01.txt","r");
    int count[1000]={0};
    int n;
    while(fscanf(f,"%d",&n)!=EOF){ count[n]++; }
    fclose(f);
    printf("%d\n",max(count)*max(count)*max(count));
    printf("%d\n",min(count)*min(count)*min(count));
    return 0;
}