x, y = map(int, input().split());
flag = False;
for i in range(x, y+1):
  if 100 % i == 0:
    flag = True;

if flag==False:
  print("No");
else:
  print("Yes");
