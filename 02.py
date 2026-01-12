a=input('请输入第一个字符串：')
b=input('请输入第二个字符串；')
for i in a:
    for j in b:
        if i==j:
            a=a.replace(i,'')
print(a)