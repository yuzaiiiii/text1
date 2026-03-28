import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体，解决中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 2. 定义数据并创建DataFrame
data = {
    '日期': ['2025-01-01', '2025-01-02', '2025-01-03', '2025-01-04', '2025-01-05', '2025-01-06', '2025-01-07', '2025-01-08'],
    '产品类别': ['电子产品', '服装鞋帽', '食品饮料', '电子产品', '家居用品', '服装鞋帽', '食品饮料', '电子产品'],
    '销售额': [12500, 8300, 5200, 15600, 7100, 9400, 6100, 14200],
    '销量': [25, 41, 130, 31, 22, 47, 152, 28],
    '成本': [7500, 4980, 2600, 9400, 3550, 5640, 3050, 8500]
}

df = pd.DataFrame(data)

# 3. 数据清洗
# 将日期列转换为datetime类型
df['日期'] = pd.to_datetime(df['日期'])

# 检查缺失值
print("=== 数据清洗 ===")
print("缺失值检查：")
print(df.isnull().sum())
print("\n数据类型检查：")
print(df.dtypes)

# 4. 核心分析
print("\n=== 核心分析 ===")

# 计算均值
print("\n各列均值：")
print(df[['销售额', '销量', '成本']].mean())

# 计算最值
print("\n各列最值：")
print(df[['销售额', '销量', '成本']].agg(['min', 'max']))

# 计算相关性
print("\n相关性矩阵：")
print(df[['销售额', '销量', '成本']].corr())

# 按产品类别分组统计
category_stats = df.groupby('产品类别')[['销售额', '销量', '成本']].agg(['sum', 'mean', 'max'])
print("\n按产品类别分组统计：")
print(category_stats)

# 计算利润
df['利润'] = df['销售额'] - df['成本']
print("\n利润数据：")
print(df[['日期', '产品类别', '利润']])

# 5. 可视化展示
# 图1：各产品类别销售总额柱状图
plt.figure(figsize=(10, 6))
category_sales = df.groupby('产品类别')['销售额'].sum().sort_values(ascending=False)
category_sales.plot(kind='bar', color='skyblue')
plt.title('各产品类别销售总额')
plt.xlabel('产品类别')
plt.ylabel('销售总额（元）')
plt.xticks(rotation=0)
plt.tight_layout()

# 图2：每日销售额和销量趋势折线图
fig, ax1 = plt.subplots(figsize=(12, 6))
ax1.set_xlabel('日期')
ax1.set_ylabel('销售额（元）', color='tab:blue')
ax1.plot(df['日期'], df['销售额'], color='tab:blue', marker='o', label='销售额')
ax1.tick_params(axis='y', labelcolor='tab:blue')
ax1.tick_params(axis='x', rotation=45)

ax2 = ax1.twinx()
ax2.set_ylabel('销量', color='tab:red')
ax2.plot(df['日期'], df['销量'], color='tab:red', marker='s', label='销量')
ax2.tick_params(axis='y', labelcolor='tab:red')

plt.title('每日销售额和销量趋势')
fig.tight_layout()

# 图3：各产品类别利润占比饼图
plt.figure(figsize=(8, 8))
category_profit = df.groupby('产品类别')['利润'].sum()
plt.pie(category_profit, labels=category_profit.index, autopct='%1.1f%%', startangle=90)
plt.title('各产品类别利润占比')
plt.tight_layout()

# 6. 结果输出
print("\n=== 结果输出 ===")
print("\n核心统计结果：")
print(f"总销售额：{df['销售额'].sum()}元")
print(f"总销量：{df['销量'].sum()}件")
print(f"总成本：{df['成本'].sum()}元")
print(f"总利润：{df['利润'].sum()}元")
print(f"单日最高销售额：{df['销售额'].max()}元（日期：{df.loc[df['销售额'].idxmax(), '日期'].date()}）")
print(f"单日最高销量：{df['销量'].max()}件（日期：{df.loc[df['销量'].idxmax(), '日期'].date()}）")
print(f"最盈利产品类别：{category_profit.idxmax()}（总利润：{category_profit.max()}元）")

# 显示所有图表
plt.show()