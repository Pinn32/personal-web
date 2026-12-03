---
title: 数据清理
date: '2024-10-10'
description: Pandas 数据处理与清洗流程：缺失值、重复值、数据重塑、表连接、分组聚合、透视表等。
tags:
- Python
- 数据处理
- Pandas
- DataFrame
aliases:
- /tutorials/data-processing/
---

<details class="fold"><summary>环境与版本</summary>

```python
python==3.12
pandas==2.2.2
```

</details>

## 处理缺失值 {#处理缺失值}

**读取 CSV 文件：**  

- 使用 `pd.read_csv(path)` 将 CSV 文件读取为 Pandas DataFrame。  
- 文件路径中的分隔符建议使用正斜杠 `/`（Windows 中也可以使用转义反斜杠 `\\`）。

```python
# 导入数据
import pandas as pd
path = "../../../src/data/beer-and-curry.csv"
df = pd.read_csv(path) # 将 CSV 文件读取为 DataFrame
df.head(2) # 查看前 2 行
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>created_at</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>text</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>06/05/2020</td>
      <td>11:11:49</td>
      <td>NaN</td>
      <td>NINE SPICES?????????????????\n?9??SPICE????NIN...</td>
      <td>https://t.co/wddjIaJTcD</td>
      <td>24</td>
      <td>12</td>
      <td>9spices</td>
      <td>??????????2-1-2 HANROKU??B1</td>
      <td>3820</td>
      <td>1961</td>
      <td>10/02/2010</td>
      <td>296</td>
      <td>False</td>
    </tr>
    <tr>
      <th>1</th>
      <td>07/07/2020</td>
      <td>08:08:54</td>
      <td>@lizzie_hubbard2 @JetsettersFlyin @suziday123 ...</td>
      <td>Thanks for the invite to join  #TravelWinePart...</td>
      <td>https://t.co/6Z7GgkJE8v</td>
      <td>6</td>
      <td>17</td>
      <td>ExpressionsSA</td>
      <td>Cape Town South Africa</td>
      <td>5088</td>
      <td>5284</td>
      <td>24/06/2011</td>
      <td>15625</td>
      <td>False</td>
    </tr>
  </tbody>
</table>
</div></div>

### 删除缺失值 {#删除缺失值}

当分析所需的列中存在缺失值时，可以使用 `dropna()` 删除对应行。

```python
# 删除 'text' 或 'retweet_count' 缺失（值为 NA 或 NaN）的行
df_clean = df.dropna(subset=["text", "retweet_count"])
```

**删除缺失值：**  

- 使用 `df.dropna()` 删除包含缺失值（NA 或 NaN）的行。  
- 默认情况下，只要某一行中至少有一个缺失值，该行就会被删除。  
- 可以通过 `subset` 指定列名列表，只根据这些列中的缺失值来决定是否删除整行。  
- `subset` 的列名集合可以使用圆括号 `()` 或方括号 `[]`。  

> **注意：** 数据预处理时，通常不需要直接删除所有包含缺失值的行。更稳妥的做法是只针对分析所需的关键列删除缺失值，以尽量保持数据准确性。  

```python
df.shape # 查看原始形状（行数和列数）
```

````out
(430, 14)
````

```python
df_clean.shape # 删除缺失值后的形状
```

````out
(429, 14)
````

### 填充缺失值 {#填充缺失值}

当缺失值应该被替换而不是删除时，可以使用 `fillna()`。

```python
# 用占位字符串填充 'mentions' 中的缺失值
df["mentions"] = df["mentions"].fillna("No Mentioned User")

# 查看 'mentions' 列中替换后的值
df.head(3)["mentions"]
```

````out
0                                    No Mentioned User
1    @lizzie_hubbard2 @JetsettersFlyin @suziday123 ...
2    @craftbeerncl! @RidgesideBrewer @Manjitskitche...
Name: mentions, dtype: object
````

**填充缺失值：**  

- 使用 `df.fillna(value)` 将某一列中的缺失值替换为指定占位值，例如字符串。  
- 如果需要更新原 DataFrame，需要将结果重新赋值回该列。  

### 替换特定值 {#替换特定值}

使用 `replace()` 可以将占位值转换为更适合后续分析的表示方式。

```python
# 将占位字符串替换为 0
df["mentions"] = df["mentions"].replace("No Mentioned User", 0)

# 查看 'mentions' 列中替换后的值
df.head(3)["mentions"]
```

````out
0                                                    0
1    @lizzie_hubbard2 @JetsettersFlyin @suziday123 ...
2    @craftbeerncl! @RidgesideBrewer @Manjitskitche...
Name: mentions, dtype: object
````

**替换特定值：**  

- 使用 `df.replace(old_value, new_value)` 替换某一列中的特定值。  
- 这常用于将占位字符串转换为更合适的形式，例如数字。  

## 重命名和创建列 {#重命名和创建列}

### 重命名列 {#重命名列}

使用 `rename()` 可以让列名更简短、更清晰。

```python
# 将 'text' 重命名为 'content'，将 'created_at' 重命名为 'date'
df = df.rename(columns={"text": "content", "created_at": "date"})

# 查看重命名后的列
df.head(2)
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>content</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>06/05/2020</td>
      <td>11:11:49</td>
      <td>0</td>
      <td>NINE SPICES?????????????????\n?9??SPICE????NIN...</td>
      <td>https://t.co/wddjIaJTcD</td>
      <td>24</td>
      <td>12</td>
      <td>9spices</td>
      <td>??????????2-1-2 HANROKU??B1</td>
      <td>3820</td>
      <td>1961</td>
      <td>10/02/2010</td>
      <td>296</td>
      <td>False</td>
    </tr>
    <tr>
      <th>1</th>
      <td>07/07/2020</td>
      <td>08:08:54</td>
      <td>@lizzie_hubbard2 @JetsettersFlyin @suziday123 ...</td>
      <td>Thanks for the invite to join  #TravelWinePart...</td>
      <td>https://t.co/6Z7GgkJE8v</td>
      <td>6</td>
      <td>17</td>
      <td>ExpressionsSA</td>
      <td>Cape Town South Africa</td>
      <td>5088</td>
      <td>5284</td>
      <td>24/06/2011</td>
      <td>15625</td>
      <td>False</td>
    </tr>
  </tbody>
</table>
</div></div>

**重命名列：**  

- 使用 `df.rename(columns={'old_name': 'new_name'})` 通过字典重命名列。  
- 这可以提高数据表的可读性和描述性。  
- 类似地，也可以使用 `index` 参数重命名索引。  

### 创建新列 {#创建新列}

在创建衍生指标前，先删除粉丝数缺失的行。

```python
# 指定特定列，用于删除含缺失值的行
df = df.dropna(subset=["user.followers_count"])

# 查看已清理的数据，其中粉丝数没有缺失值
df.head(2)
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>content</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>06/05/2020</td>
      <td>11:11:49</td>
      <td>0</td>
      <td>NINE SPICES?????????????????\n?9??SPICE????NIN...</td>
      <td>https://t.co/wddjIaJTcD</td>
      <td>24</td>
      <td>12</td>
      <td>9spices</td>
      <td>??????????2-1-2 HANROKU??B1</td>
      <td>3820</td>
      <td>1961</td>
      <td>10/02/2010</td>
      <td>296</td>
      <td>False</td>
    </tr>
    <tr>
      <th>1</th>
      <td>07/07/2020</td>
      <td>08:08:54</td>
      <td>@lizzie_hubbard2 @JetsettersFlyin @suziday123 ...</td>
      <td>Thanks for the invite to join  #TravelWinePart...</td>
      <td>https://t.co/6Z7GgkJE8v</td>
      <td>6</td>
      <td>17</td>
      <td>ExpressionsSA</td>
      <td>Cape Town South Africa</td>
      <td>5088</td>
      <td>5284</td>
      <td>24/06/2011</td>
      <td>15625</td>
      <td>False</td>
    </tr>
  </tbody>
</table>
</div></div>

**创建新列：**  

- 首先使用 `df.dropna(subset=['column'])` 清理相关列中的缺失值。  

#### 对现有列进行基础运算 {#对现有列进行基础运算}

可以对现有列进行向量化计算，并将结果保存为新列。

```python
# 通过将 'user.followers_count' 除以 1000 创建新列 'followers_k'
df["followers_k"] = df["user.followers_count"] / 1000

# 同时查看新列和原始粉丝数
df.head(3)[["followers_k", "user.followers_count"]]
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>followers_k</th>
      <th>user.followers_count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>3.820</td>
      <td>3820</td>
    </tr>
    <tr>
      <th>1</th>
      <td>5.088</td>
      <td>5088</td>
    </tr>
    <tr>
      <th>2</th>
      <td>0.446</td>
      <td>446</td>
    </tr>
  </tbody>
</table>
</div></div>

**创建新列：**  

- 可以通过对现有列进行向量化运算创建新列，例如 `df['new_col'] = df['existing_col'] / 1000`。  

#### 应用自定义函数 {#应用自定义函数}

当转换逻辑用命名函数表达更清晰时，可以先定义可复用函数。

```python
# 定义函数，用于计算百分比形式的互动率（Engagement Rate: ER）
def calc_er(engagement_count, follower_count):
    return (engagement_count / follower_count) * 100
```

```python
# 应用计算出的互动率，并赋值给新列 'er_rt_fo'
df["er_rt_fo"] = calc_er(
    df["retweet_count"],
    df["user.followers_count"],
)

# 同时查看新的互动率列和原始指标
df.head(3)[["er_rt_fo", "retweet_count", "user.followers_count"]]
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>er_rt_fo</th>
      <th>retweet_count</th>
      <th>user.followers_count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0.628272</td>
      <td>24</td>
      <td>3820</td>
    </tr>
    <tr>
      <th>1</th>
      <td>0.117925</td>
      <td>6</td>
      <td>5088</td>
    </tr>
    <tr>
      <th>2</th>
      <td>0.896861</td>
      <td>4</td>
      <td>446</td>
    </tr>
  </tbody>
</table>
</div></div>

```python
# 可视化互动率与另外两个指标之间的关系
ax = df[["er_rt_fo", "retweet_count", "user.followers_count"]].plot(
    subplots=True,
    title="Engagement Rate vs Retweets and Followers",
)
```

<figure style="max-width:592px"><img src="./index_files/figure-html/cell-14-output-1.png" alt="" loading="lazy"></figure>

**创建新列：**  

- 对于更复杂的计算，可以先定义函数，例如效率比率：ER = (effective cost / full cost) * 100。  
- 将函数应用到 DataFrame 的列上，即可生成新的指标列。  
- 如有需要，可以使用 `.values` 从 Series 中提取数组值。  
- 可以使用 `df.plot()` 进行快速可视化；`subplots=True` 会生成分面图，`figsize` 控制尺寸，`kind` 控制图形类型（默认是 `'line'`，也可以使用 `'bar'`、`'hist'`、`'scatter'`、`'pie'`）。  

## 查找重复值 {#查找重复值}

使用 `duplicated()` 删除完全重复的行。

```python
# 删除完全重复的行（保留第一次出现的记录）
# ~ 是取反运算符
df = df[~df.duplicated()]
```

**查找重复值：**  

- 使用 `df.duplicated()` 识别重复行；它会返回一个布尔值 Series。  
- 使用 `~df.duplicated()` 可以只保留非重复行。  
- 可以通过 `subset` 指定列名列表，只根据这些列判断是否重复。  
- 使用 `keep=False` 可以标记所有重复项。  

通过指定列子集，可以找出同一个用户在同一天发布多条内容的记录。

```python
# 根据 'user' 和 'date' 列查找重复行（保留所有重复记录）
df[df.duplicated(subset=["user", "date"], keep=False)].head(2)
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>content</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
      <th>followers_k</th>
      <th>er_rt_fo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>7</th>
      <td>29/02/2020</td>
      <td>14:42:01</td>
      <td>@MCRCycleSam @CatrionaSwanson @bricycle @marty...</td>
      <td>A gathering of UK transport activists; cycle s...</td>
      <td>https://t.co/OcyyKkhmUh</td>
      <td>3</td>
      <td>15</td>
      <td>davelostdave</td>
      <td>somewhere</td>
      <td>459</td>
      <td>1287</td>
      <td>15/06/2009</td>
      <td>23700</td>
      <td>False</td>
      <td>0.459</td>
      <td>0.653595</td>
    </tr>
    <tr>
      <th>10</th>
      <td>29/02/2020</td>
      <td>23:41:58</td>
      <td>@CatrionaSwanson @Chris_Boardman @Chris_Boardman</td>
      <td>Maybe we could put the spotlight on #Bradford ...</td>
      <td>https://t.co/0ExO7wr1ld</td>
      <td>3</td>
      <td>11</td>
      <td>davelostdave</td>
      <td>somewhere</td>
      <td>459</td>
      <td>1287</td>
      <td>15/06/2009</td>
      <td>23700</td>
      <td>False</td>
      <td>0.459</td>
      <td>0.653595</td>
    </tr>
  </tbody>
</table>
</div></div>

## 重新排序和重塑数据 {#重新排序和重塑数据}

使用 `sort_values()` 按多个列对行排序。

```python
# 先按 'retweet_count'，再按 'user.followers_count' 降序排序
df.sort_values(
    by=["retweet_count", "user.followers_count"],
    ascending=False,
).head(2)
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>content</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
      <th>followers_k</th>
      <th>er_rt_fo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>06/05/2020</td>
      <td>11:11:49</td>
      <td>0</td>
      <td>NINE SPICES?????????????????\n?9??SPICE????NIN...</td>
      <td>https://t.co/wddjIaJTcD</td>
      <td>24</td>
      <td>12</td>
      <td>9spices</td>
      <td>??????????2-1-2 HANROKU??B1</td>
      <td>3820</td>
      <td>1961</td>
      <td>10/02/2010</td>
      <td>296</td>
      <td>False</td>
      <td>3.820</td>
      <td>0.628272</td>
    </tr>
    <tr>
      <th>1</th>
      <td>07/07/2020</td>
      <td>08:08:54</td>
      <td>@lizzie_hubbard2 @JetsettersFlyin @suziday123 ...</td>
      <td>Thanks for the invite to join  #TravelWinePart...</td>
      <td>https://t.co/6Z7GgkJE8v</td>
      <td>6</td>
      <td>17</td>
      <td>ExpressionsSA</td>
      <td>Cape Town South Africa</td>
      <td>5088</td>
      <td>5284</td>
      <td>24/06/2011</td>
      <td>15625</td>
      <td>False</td>
      <td>5.088</td>
      <td>0.117925</td>
    </tr>
  </tbody>
</table>
</div></div>

**重新排序和重塑：**  

- 使用 `df.sort_values(by=['col1', 'col2'], ascending=False)` 可以按多个列进行降序排序。  
- 使用 `df.transpose()` 可以交换行和列。  

当需要切换行和列以便检查数据时，可以转置 DataFrame。

```python
df.transpose().head(3) # 查看行列互换后的 DataFrame
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>0</th>
      <th>1</th>
      <th>2</th>
      <th>3</th>
      <th>4</th>
      <th>5</th>
      <th>6</th>
      <th>7</th>
      <th>8</th>
      <th>9</th>
      <th>...</th>
      <th>420</th>
      <th>421</th>
      <th>422</th>
      <th>423</th>
      <th>424</th>
      <th>425</th>
      <th>426</th>
      <th>427</th>
      <th>428</th>
      <th>429</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>date</th>
      <td>06/05/2020</td>
      <td>07/07/2020</td>
      <td>31/03/2020</td>
      <td>29/05/2020</td>
      <td>28/11/2020</td>
      <td>01/07/2020</td>
      <td>08/01/2020</td>
      <td>29/02/2020</td>
      <td>03/05/2020</td>
      <td>16/01/2020</td>
      <td>...</td>
      <td>10/04/2020</td>
      <td>27/11/2020</td>
      <td>09/12/2020</td>
      <td>25/03/2020</td>
      <td>25/06/2020</td>
      <td>30/12/2020</td>
      <td>30/08/2020</td>
      <td>04/03/2020</td>
      <td>10/08/2020</td>
      <td>07/03/2020</td>
    </tr>
    <tr>
      <th>utc_time</th>
      <td>11:11:49</td>
      <td>08:08:54</td>
      <td>13:39:02</td>
      <td>20:58:17</td>
      <td>04:46:37</td>
      <td>06:35:04</td>
      <td>10:26:36</td>
      <td>14:42:01</td>
      <td>17:05:51</td>
      <td>17:50:08</td>
      <td>...</td>
      <td>23:23:26</td>
      <td>23:31:09</td>
      <td>23:32:06</td>
      <td>23:36:02</td>
      <td>23:38:41</td>
      <td>23:45:00</td>
      <td>23:54:19</td>
      <td>23:55:19</td>
      <td>23:55:38</td>
      <td>23:59:42</td>
    </tr>
    <tr>
      <th>mentions</th>
      <td>0</td>
      <td>@lizzie_hubbard2 @JetsettersFlyin @suziday123 ...</td>
      <td>@craftbeerncl! @RidgesideBrewer @Manjitskitche...</td>
      <td>@StCannas @keralankaravan</td>
      <td>@yooneedmorejodi</td>
      <td>0</td>
      <td>0</td>
      <td>@MCRCycleSam @CatrionaSwanson @bricycle @marty...</td>
      <td>@DrewPritchard</td>
      <td>@Nellachops73 @MotorheadBeer @CameronsBrewery ...</td>
      <td>...</td>
      <td>@ashley_collings</td>
      <td>@101andyhibberd</td>
      <td>@MariaMo71609443 @jckiker @ScottAdamsSays</td>
      <td>@lonelyplanet</td>
      <td>0</td>
      <td>@Photos_in_Chile</td>
      <td>@jesshousty @WilliamHousty</td>
      <td>@beer_porter @siretoknote</td>
      <td>0</td>
      <td>0</td>
    </tr>
  </tbody>
</table>
<p>3 rows × 430 columns</p>
</div></div>

## 连接数据 {#连接数据}

读取第二个数据集，并使用 `concat()` 合并。

```python
path2 = "../../../src/data/keto-and-vegan.csv"
df2 = pd.read_csv(path2, encoding="latin-1") # 加载 df
df2.head(2) # 查看前 2 行
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>created_at</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>text</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>01/01/2020</td>
      <td>23:10:27</td>
      <td>@BioLayne</td>
      <td>is one of the most respected and unbiased nutr...</td>
      <td>https://t.co/WDDhoIvXl5</td>
      <td>0</td>
      <td>0</td>
      <td>Eric_OGrey</td>
      <td>Sacramento, CA</td>
      <td>2333</td>
      <td>1084</td>
      <td>10/03/2016</td>
      <td>23996</td>
      <td>False</td>
    </tr>
    <tr>
      <th>1</th>
      <td>02/01/2020</td>
      <td>18:16:26</td>
      <td>@greggprescott1</td>
      <td>I am O +, which is high protein, than fat, the...</td>
      <td>https://t.co/1hBpp6MGnu</td>
      <td>0</td>
      <td>0</td>
      <td>Glory32X</td>
      <td>Belgium</td>
      <td>636</td>
      <td>64</td>
      <td>11/07/2009</td>
      <td>22357</td>
      <td>False</td>
    </tr>
  </tbody>
</table>
</div></div>

将列结构匹配的数据表纵向追加：

```python
# 纵向拼接 df 和 df2（堆叠行）
pd.concat([df, df2]).iloc[428:432,] # 查看第 428 到 431 行
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>content</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
      <th>followers_k</th>
      <th>er_rt_fo</th>
      <th>created_at</th>
      <th>text</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>428</th>
      <td>10/08/2020</td>
      <td>23:55:38</td>
      <td>0</td>
      <td>Made the terrible horrible no-good mistake of ...</td>
      <td>https://t.co/AF23qFRBTv</td>
      <td>0</td>
      <td>3</td>
      <td>elizvogt</td>
      <td>NYC now, Texas forever</td>
      <td>687</td>
      <td>1105</td>
      <td>07/03/2011</td>
      <td>39909</td>
      <td>False</td>
      <td>0.687</td>
      <td>0.0</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>429</th>
      <td>07/03/2020</td>
      <td>23:59:42</td>
      <td>0</td>
      <td>This is how I'm celebrating tonight y'all! Bee...</td>
      <td>https://t.co/Fh7wRYCguR</td>
      <td>0</td>
      <td>30</td>
      <td>Rose262</td>
      <td>Atlanta, GA</td>
      <td>1776</td>
      <td>1121</td>
      <td>10/05/2009</td>
      <td>30246</td>
      <td>False</td>
      <td>1.776</td>
      <td>0.0</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>0</th>
      <td>NaN</td>
      <td>23:10:27</td>
      <td>@BioLayne</td>
      <td>NaN</td>
      <td>https://t.co/WDDhoIvXl5</td>
      <td>0</td>
      <td>0</td>
      <td>Eric_OGrey</td>
      <td>Sacramento, CA</td>
      <td>2333</td>
      <td>1084</td>
      <td>10/03/2016</td>
      <td>23996</td>
      <td>False</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>01/01/2020</td>
      <td>is one of the most respected and unbiased nutr...</td>
    </tr>
    <tr>
      <th>1</th>
      <td>NaN</td>
      <td>18:16:26</td>
      <td>@greggprescott1</td>
      <td>NaN</td>
      <td>https://t.co/1hBpp6MGnu</td>
      <td>0</td>
      <td>0</td>
      <td>Glory32X</td>
      <td>Belgium</td>
      <td>636</td>
      <td>64</td>
      <td>11/07/2009</td>
      <td>22357</td>
      <td>False</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>02/01/2020</td>
      <td>I am O +, which is high protein, than fat, the...</td>
    </tr>
  </tbody>
</table>
</div></div>

**连接数据：**  

- 使用 `pd.read_csv()` 读取额外数据集，必要时指定 `encoding`。  
- 使用 `pd.concat([df1, df2])` 可以将列结构匹配的 DataFrame 纵向拼接。  
- 使用 `.reset_index(drop=True)` 可以重置索引，使合并后的行索引连续。  

拼接后，如果希望得到连续的行索引，可以重置索引。

```python
# 拼接 df 和 df2，然后重置索引
pd.concat([df, df2]).reset_index(drop=True).iloc[428:432,]
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>utc_time</th>
      <th>mentions</th>
      <th>content</th>
      <th>url</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>user</th>
      <th>user.location</th>
      <th>user.followers_count</th>
      <th>user.friends_count</th>
      <th>user.created_at</th>
      <th>user.favourites_count</th>
      <th>user.verified</th>
      <th>followers_k</th>
      <th>er_rt_fo</th>
      <th>created_at</th>
      <th>text</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>428</th>
      <td>10/08/2020</td>
      <td>23:55:38</td>
      <td>0</td>
      <td>Made the terrible horrible no-good mistake of ...</td>
      <td>https://t.co/AF23qFRBTv</td>
      <td>0</td>
      <td>3</td>
      <td>elizvogt</td>
      <td>NYC now, Texas forever</td>
      <td>687</td>
      <td>1105</td>
      <td>07/03/2011</td>
      <td>39909</td>
      <td>False</td>
      <td>0.687</td>
      <td>0.0</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>429</th>
      <td>07/03/2020</td>
      <td>23:59:42</td>
      <td>0</td>
      <td>This is how I'm celebrating tonight y'all! Bee...</td>
      <td>https://t.co/Fh7wRYCguR</td>
      <td>0</td>
      <td>30</td>
      <td>Rose262</td>
      <td>Atlanta, GA</td>
      <td>1776</td>
      <td>1121</td>
      <td>10/05/2009</td>
      <td>30246</td>
      <td>False</td>
      <td>1.776</td>
      <td>0.0</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>430</th>
      <td>NaN</td>
      <td>23:10:27</td>
      <td>@BioLayne</td>
      <td>NaN</td>
      <td>https://t.co/WDDhoIvXl5</td>
      <td>0</td>
      <td>0</td>
      <td>Eric_OGrey</td>
      <td>Sacramento, CA</td>
      <td>2333</td>
      <td>1084</td>
      <td>10/03/2016</td>
      <td>23996</td>
      <td>False</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>01/01/2020</td>
      <td>is one of the most respected and unbiased nutr...</td>
    </tr>
    <tr>
      <th>431</th>
      <td>NaN</td>
      <td>18:16:26</td>
      <td>@greggprescott1</td>
      <td>NaN</td>
      <td>https://t.co/1hBpp6MGnu</td>
      <td>0</td>
      <td>0</td>
      <td>Glory32X</td>
      <td>Belgium</td>
      <td>636</td>
      <td>64</td>
      <td>11/07/2009</td>
      <td>22357</td>
      <td>False</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>02/01/2020</td>
      <td>I am O +, which is high protein, than fat, the...</td>
    </tr>
  </tbody>
</table>
</div></div>

## 分组和聚合 {#分组和聚合}

使用 `groupby()` 搭配 `agg()` 可以按组计算汇总统计值。下面的例子会计算每个用户的总转发量和平均粉丝数。

```python
# 按 'user' 分组，然后对 'retweet_count' 求和，
# 对 'user.followers_count' 求平均值
df_agg = df.groupby("user").agg(
    {"retweet_count": "sum", "user.followers_count": "mean",}
)

# 查看聚合结果
df_agg.head(3)
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>retweet_count</th>
      <th>user.followers_count</th>
    </tr>
    <tr>
      <th>user</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1nnkeeper</th>
      <td>0</td>
      <td>557.0</td>
    </tr>
    <tr>
      <th>353a9f40f97e4a9</th>
      <td>2</td>
      <td>4440.0</td>
    </tr>
    <tr>
      <th>6M70_JET</th>
      <td>0</td>
      <td>548.0</td>
    </tr>
  </tbody>
</table>
</div></div>

**分组和聚合：**  

- 使用 `df.groupby('column').agg({'col1': 'sum', 'col2': 'mean'})` 可以按某一列分组，并计算聚合统计值。  
- 可以使用 `df[~df.duplicated(subset='column')].shape` 或 `df['column'].nunique()` 检查分组数量。  

可以将分组结果与唯一用户数量进行比较：

```python
# 通过基于 'user' 列删除重复值来统计唯一用户
df[~df.duplicated(subset="user")].shape
```

````out
(390, 16)
````

```python
# 或者直接用 nunique() 统计唯一用户数量
df["user"].nunique()
```

````out
390
````

## Melt 和 Pivot {#melt-和-pivot}

### Melt 数据 {#melt-数据}

**Melt: wide → long**  

使用 `melt()` 可以将宽表转换为长表，便于分析和绘图。

```python
# 创建一个包含宠物类型和数量的宽格式示例 DataFrame
df_wide = pd.DataFrame(
    data=[
        ["cat", 4, 5],
        ["dog", 7, 4],
        ["rabbit", 2, 3],
    ],
    columns=["pet", "male", "female"],
)

df_wide # 查看该 DataFrame
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>pet</th>
      <th>male</th>
      <th>female</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>cat</td>
      <td>4</td>
      <td>5</td>
    </tr>
    <tr>
      <th>1</th>
      <td>dog</td>
      <td>7</td>
      <td>4</td>
    </tr>
    <tr>
      <th>2</th>
      <td>rabbit</td>
      <td>2</td>
      <td>3</td>
    </tr>
  </tbody>
</table>
</div></div>

不传入参数时，`melt()` 会将所有列折叠为 variable-value 形式。

```python
df_wide.melt() # 将所有列转换为变量-值对（转换为长表）
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>variable</th>
      <th>value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>pet</td>
      <td>cat</td>
    </tr>
    <tr>
      <th>1</th>
      <td>pet</td>
      <td>dog</td>
    </tr>
    <tr>
      <th>2</th>
      <td>pet</td>
      <td>rabbit</td>
    </tr>
    <tr>
      <th>3</th>
      <td>male</td>
      <td>4</td>
    </tr>
    <tr>
      <th>4</th>
      <td>male</td>
      <td>7</td>
    </tr>
    <tr>
      <th>5</th>
      <td>male</td>
      <td>2</td>
    </tr>
    <tr>
      <th>6</th>
      <td>female</td>
      <td>5</td>
    </tr>
    <tr>
      <th>7</th>
      <td>female</td>
      <td>4</td>
    </tr>
    <tr>
      <th>8</th>
      <td>female</td>
      <td>3</td>
    </tr>
  </tbody>
</table>
</div></div>

可以指定标识符列和值列，得到结构更清晰的长表。

```python
melted_df = pd.melt(
    df_wide,
    id_vars=["pet"], # 保留 'pet' 作为标识符列
    value_vars=["male", "female"], # 值列
    var_name="sex", # 新变量列的名称
    value_name="count", # 新值列的名称
)
```

### Pivot 数据 {#pivot-数据}

**Pivot: long → wide**  

将长表重新转换回宽表：

```python
df_pivot = melted_df.pivot(
    index="pet", # 标识符列变为索引
    columns="sex", # 变量列中的类别变为新列
    values="count", # 值列变为新的数值
).reset_index() # 重置索引，将 'pet' 转回普通列

df_pivot.columns.name = None # 移除列索引的名称

df_pivot # 查看透视后的 DataFrame
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>pet</th>
      <th>female</th>
      <th>male</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>cat</td>
      <td>5</td>
      <td>4</td>
    </tr>
    <tr>
      <th>1</th>
      <td>dog</td>
      <td>4</td>
      <td>7</td>
    </tr>
    <tr>
      <th>2</th>
      <td>rabbit</td>
      <td>3</td>
      <td>2</td>
    </tr>
  </tbody>
</table>
</div></div>

当 index/column 组合存在重复值时，应使用 `pivot_table()` 而不是 `pivot()`，并指定类似 `aggfunc='mean'` 的聚合函数来汇总重复项。

例如，如果存在重复的宠物记录：

```python
# 创建一个包含重复宠物记录的示例 DataFrame
df_long = pd.DataFrame(
    data=[
        ["cat", "male", 4],
        ["cat", "female", 5],
        ["dog", "female", 7],
        ["dog", "male", 4],
        ["rabbit", "male", 2],
        ["rabbit", "female", 3],
    ],
    columns=["pet", "sex", "count"],
)
df_long # 查看包含重复值的长格式 DataFrame
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>pet</th>
      <th>sex</th>
      <th>count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>cat</td>
      <td>male</td>
      <td>4</td>
    </tr>
    <tr>
      <th>1</th>
      <td>cat</td>
      <td>female</td>
      <td>5</td>
    </tr>
    <tr>
      <th>2</th>
      <td>dog</td>
      <td>female</td>
      <td>7</td>
    </tr>
    <tr>
      <th>3</th>
      <td>dog</td>
      <td>male</td>
      <td>4</td>
    </tr>
    <tr>
      <th>4</th>
      <td>rabbit</td>
      <td>male</td>
      <td>2</td>
    </tr>
    <tr>
      <th>5</th>
      <td>rabbit</td>
      <td>female</td>
      <td>3</td>
    </tr>
  </tbody>
</table>
</div></div>

要将这个长表转换回宽表，可以使用 `pivot_table()` 处理重复项：

```python
# 创建透视表，对重复记录的数量取平均值
(df_long
.pivot_table(
    index="pet",
    columns="sex",
    values="count",
    aggfunc="mean", # 对重复记录的数量取平均值
)
.rename_axis(None, axis=1) # 移除列标题的名称
.rename_axis(None) # 移除索引的名称
)
```

<div class="outhtml"><div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }
    .dataframe tbody tr th {
        vertical-align: top;
    }
    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>female</th>
      <th>male</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>cat</th>
      <td>5.0</td>
      <td>4.0</td>
    </tr>
    <tr>
      <th>dog</th>
      <td>7.0</td>
      <td>4.0</td>
    </tr>
    <tr>
      <th>rabbit</th>
      <td>3.0</td>
      <td>2.0</td>
    </tr>
  </tbody>
</table>
</div></div>
