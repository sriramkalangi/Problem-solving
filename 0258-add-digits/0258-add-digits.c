int addDigits(int num) {

    if(num<10){
        return num;
    }
    else{
   while(num>=10){
    int sum=0;
    while(num>0){
        int d=num%10;
        sum+=d;
        num=num/10;
    }
    num=sum;
   }
   return num;
}
}