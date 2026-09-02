def array(arr):
  s=set(arr)
  sum=0
  for i in s:
    sum+=i
  return sum/len(s) 
if __name__=="__main__":
  n=int(input())
  arr=list(map(int,input().split())
  print(array(arr)," is average")
