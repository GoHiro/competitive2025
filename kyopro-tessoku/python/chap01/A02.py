x, y = map(int, input().split());
l = list(map(int, input().split()));
flag = False;
for i in range(x):
  if l[i] == y:
    flag = True;

if flag==False:
  print("No");
else:
  print("Yes");
