import pandas as pd
import numpy as np

import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv("11.csv", encoding="gbk", header=None,error_bad_lines=False)
# 为数据框指定行索引
# df.index = range(len(df))
# 为数据框指定列索引
df.columns = ["岗位名","公司名","薪资","工作地点","公司类型","公司规模","行业","工作描述"]            #读取数据的列名 p161
# 去重之前的记录数
# print("去重之前的记录数",df.shape)
# 记录去重
df.drop_duplicates(subset=["公司名","岗位名"],inplace=True)   # 去除重复的几列行数据

# print("去重之后的记录数",df.shape)
#删除空值，删除所有包含NaN的行
df=df.dropna()


# 对岗位名字段的处理
df["岗位名"].value_counts()            #value_counts统计岗位数   #将岗位名中的大写英文字母统一转换为小写字母
df["岗位名"] = df["岗位名"].apply(lambda x: x.lower())

# 构造想要分析的目标岗位，做一个数据筛选
# df.shape  #查看行数和列数
target_job = ['数据库']
index = [df["岗位名"].str.count(i) for i in target_job]
index = np.array(index).sum(axis=0) > 0                 #axis=0：    1个维度上求和
job_info = df[index]
job_info.shape

job_list = []
job_list = np.array(job_list)
def rename(x=None,job_list=job_list):       #在形参中默认有值的参数，缺省参数，也是形参
    index = [i in x for i in job_list]
    if sum(index) > 0:
        return job_list[index][0]
    else:
        return x
job_info["岗位名"] = job_info["岗位名"].apply(rename)
job_info["岗位名"].value_counts()[:10]


#薪资清洗       #取中间值
df['薪资']=df['薪资'].apply(lambda x:x.split('\/')[0])      #匿名函数临时定义，apply()只是整个df上任意一列或多列，或者一行或多行， 即可在任意轴操作。 在一列使用apply时，跟map效果一样。 多列时只能用apply。按照'\/'分割
#通过正则分割薪资                                            #df.apply(function,axis)对一行或一列做出一些操作（axis=1遍历行，axis=0遍历列）
df['薪资2']=df['薪资'].str.extract(('(\d+.\d-\d+.\d+|\d+.\d+-\d+|\d-\d.\d|\d+-\d+)(万|千)'))[0]           #str.extract()，可用正则从字符数据中抽取匹配的数据，只返回第一个匹配的数据。
df['薪资']=df['薪资万千']=df['薪资'].str.extract(('(\d+.\d-\d+.\d+|\d+.\d+-\d+|\d-\d.\d|\d+-\d+)(万|千)'))[1]


#去除空值
df=df.dropna()
#查看数据
# df.info()
# 通过两数的和/2得到平均值薪资3
df['薪资3']=df['薪资2'].apply(lambda x:(float(x.split('-')[0])+float(x.split('-')[1]))/2)

a=zip(df['薪资3'],df['薪资万千'])
b=[]
#如果是千就*1000反之*10000
for i in a:
    if i[1]=='千':
        b.append(i[0]*1000)
    else:
        b.append(i[0]*10000)
df['薪资']=b
df['薪资']=df['薪资'].apply(int)
df=df.drop("薪资2",axis=1)
df=df.drop("薪资3",axis=1) #删除多余列
df=df.drop("薪资万千",axis=1) #删除多余列

# print(job_info["工资"])

# 工作地点字段的处理
address_list = ['北京', '上海', '广州', '深圳', '杭州', '苏州', '长沙',
                '武汉', '天津', '成都', '西安', '东莞', '合肥', '佛山',
                '宁波', '南京', '重庆', '长春', '郑州', '常州', '福州',
                '沈阳', '济南', '宁波', '厦门', '贵州', '珠海', '青岛',
                '中山', '大连', '昆山', "惠州", "哈尔滨", "昆明", "南昌",
                "无锡","贵阳","金华","南通","清远","南宁","淮安","石家庄",
                "镇江","湛江","泉州","株洲","嘉兴","扬州","荆州","泰州",
                "湖州","兰州","宜昌"]

address_list = np.array(address_list)       #将列表转为数组


def rename(x=None, address_list=address_list):
    index = [i in x for i in address_list]
    if sum(index) > 0:
        return address_list[index][0]
    else:
        return x


df["工作地点"] = df["工作地点"].apply(rename)
df["工作地点"].value_counts()


# 导出为新的 excel
feature = ["岗位名","公司名","薪资","工作地点","公司类型","公司规模","行业","工作描述"]
final_df = df[feature]
df.to_excel(r"z清洗完成.xlsx",encoding="gbk",index=None)
