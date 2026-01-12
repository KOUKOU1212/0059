a=["Alan Turing", "Grace Hopper", "Ada Lovelace", "Donald Knuth", "Barbara Liskov", "John McCarthy"]
print("原始数组内容：")
for i in a:
    print(i)
# 按照姓名的首字母进行排序
a.sort(key=lambda x: x.split()[1]) # 按照姓名的第二部分（姓氏）进行排序
# 输出排序后的数组内容
print("\n按照姓名的首字母排序后的数组内容:")
for i in a:
   print(i)