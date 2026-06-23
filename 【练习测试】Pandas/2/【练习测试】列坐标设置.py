import pandas
# 设定打印对其为中文格式
pandas.set_option("display.unicode.east_asian_width",True)

# 设置第一列为各列标题
表格 = pandas.read_csv("某班成绩.csv",index_col = 0)
表格.to_csv("123.csv")

print("表格：")
print(表格)
print("")
print("横轴：")
print(list(表格.columns))
print("纵轴：")
print(list(表格.index))
print("")
print("")
input("回车继续")