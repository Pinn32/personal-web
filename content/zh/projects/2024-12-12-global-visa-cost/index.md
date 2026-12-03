---
title: 全球签证费用地区分析
date: '2024-12-12'
description: 跨国签证费用的比较研究，探索可负担性与地理分布规律。
tags:
- Python
- EDA
- 桑基图
- 地图可视化
- 可视化
aliases:
- /projects/global-visa-cost/
libs:
- plotly-py
---

<details class="fold"><summary>环境与版本</summary>

```python
python==3.12
pandas==2.2.2
matplotlib==3.9.x
plotly==5.24.1
```

</details>

## 简介 {#简介}

本项目使用由欧洲大学学院移民政策中心研究人员创建的全球签证费用数据集 (Recchi et al., 2020)，该数据集提供了 2019 年各国家对之间七类签证费用的详细信息（详细说明见[附录](#appendix)）。数据主要通过手动从各国政府官网收集。以下各节将使用三种交互式图表——桑基图、条形图和等值线地图——对数据进行可视化。

<details class="fold"><summary>代码</summary>

```python
import pandas as pd  # 用于处理 DataFrame

# 定义数据集文件路径并读取数据集
path = "../../../src/data/GMP_GlobalVisaCostDataset_version1.1.csv"
df = pd.read_csv(path, delimiter='\t') # 读取以制表符分隔的 CSV 文件

#【delimiter】
# 该参数指定读取 CSV 文件时使用的分隔符，
# 其中 '\t' 表示制表符（Pandas, 2024e）。
```

</details>

## 数据可视化与分析 {#数据可视化与分析}

### 桑基图 {#桑基图}

#### 数据清洗 {#数据清洗}

<details class="fold"><summary>代码</summary>

```python
## 定义新变量 df0，用于存储指定列中不含缺失值的 DataFrame，
# 从而确保桑基图只包含有效节点。

df0 = df.dropna(
    subset=[
        'tourist_visa',
        'source',
        'source_region',
        'source_subregion',
    ]
)

#【.dropna()】
# 该方法会删除包含任意缺失值的行（Pandas, 2024b）。

#【subset】
# 该参数指定删除缺失值时需要考虑哪些列。在本例中，
# 这些列将用于创建桑基图。

# 为了简化分析，本项目仅使用最常见的旅游签证数据
# (Recchi et al., 2021, p. 7)。
```

</details>

#### 定义节点 {#定义节点}

<details class="fold"><summary>代码</summary>

```python
##############################################################################
## 定义列表，用于存储节点标签
source_region_labels = list(df0['source_region'].unique())
source_subregion_labels = list(df0['source_subregion'].unique())

#【.unique()】
# 该方法会从 Series 对象中返回一个包含唯一值列表的 Array 对象
# (Pandas, 2024f)。在本例中，DataFrame df0 中的
# 'source_region' 和 'source_subregion' 列作为 Series 对象，
# 且缺失值已通过 .dropna() 方法删除。随后使用 .unique() 方法
# 从各列返回包含唯一值列表的 Array 对象。这些值将用于创建节点标签。

#【list()】
# 该 Python 内置函数（也是类）会将输入转换为列表（Python, 2024a）。
# 在本例中，它用于将上述 Array 对象转换为 Python 列表对象。

##############################################################################
## 合并列表，定义一个包含全部节点标签的完整列表
node_labels = ['World'] + source_region_labels + source_subregion_labels

#【+】
# 该运算符会将两个或多个序列（如列表）拼接成一个序列
# (Python, 2024b)。在本例中，它用于将多个节点标签列表合并为一个列表。

#【'World'】
# 'World' 被添加到列表开头，作为根节点标签。

##############################################################################
## 定义可迭代的 range 对象，用于存储各节点的索引
node_ids = range(len(node_labels))

#【len()】
# 该 Python 内置函数会返回对象中的项目数量（即对象长度），
# 对象可以是序列（如列表）或集合（如字典）（Python, 2024a）。
# 在本例中，它用于返回存储全部节点标签的 node_labels 列表长度，
# 该长度等于 23。

#【range()】
# 该 Python 内置函数（也是类）会返回一个数字序列，
# 默认从 0 开始（Python, 2024a）。在本例中，
# range(23) 表示从 0 到 22，正好对应 node_labels 列表中各项的索引。

##############################################################################
## 定义字典，用于存储各节点的标签与索引
nodes = dict(zip(node_labels, node_ids))

#【zip()】
# 该 Python 内置函数会并行迭代多个可迭代对象，
# 并生成由各对象对应元素组成的元组（Python, 2024a）。

#【dict()】
# 该 Python 内置函数（也是类）会从两个或多个序列创建字典
# (Python, 2024a)。在本例中，它用于创建一个字典，
# 其中键为节点标签，值为节点标签对应的索引。
```

</details>

#### 定义链接 {#定义链接}

<details class="fold"><summary>代码</summary>

```python
##############################################################################
## 创建聚合后的 DataFrame，用于存储相关数据，
# 并计算指向各子地区链接的数值。
to_subregion_value = df0.groupby('source_subregion').agg(
    {
    'source_region':'first', # 各子地区所属地区
    'tourist_visa':'mean', # 各子地区的旅游签证费用均值
    }
)

#【.groupby()】
# 该方法用于根据 'source_region' 列对 df0 中的行进行分组。

#【.agg()】
# 该方法用于计算各分组内数值的聚合结果。

#【'first'】
# 该聚合函数会返回 DataFrameGroupBy 对象中各分组内每列的第一个值
# (Pandas, 2024a)。在本例中，它用于选择各子地区分组中遇到的第一个地区
# （即该子地区所属地区）。

##############################################################################
## 创建聚合后的 DataFrame，用于存储指向各地区链接的数值。
to_region_value = (
    to_subregion_value
    .groupby('source_region')
    .agg({'tourist_visa':'sum'})
)

##############################################################################
## 创建空列表，用于存储每条链接的来源、目标和值
sources = [] # 用于填入来源节点在节点标签中的索引
targets = [] # 用于填入目标节点在节点标签中的索引
values = [] # 用于填入每条链接的数值（tourist_visa）

## 从 'World' 到各地区
for region in source_region_labels:

    # 将 'World' 作为来源节点加入列表
    sources.append(nodes['World'])

    # 将各地区作为目标节点加入列表
    targets.append(nodes[region])

    # 将 df0_agg1 中各地区的数值作为对应链接的值加入列表
    values.append(to_region_value.loc[region,'tourist_visa'])

## 从各地区到各子地区
for subregion in source_subregion_labels:

    # 将对应地区作为来源节点加入列表
    # 获取对应地区
    region = to_subregion_value.loc[subregion,'source_region']
    sources.append(nodes[region])

    # 将各子地区作为目标节点加入列表
    targets.append(nodes[subregion])

    # 将 df0_agg2 中各子地区的数值作为对应链接的值加入列表
    values.append(to_subregion_value.loc[subregion,'tourist_visa'])
```

</details>

#### 配色方案 {#配色方案}

<details class="fold"><summary>代码</summary>

```python
print("地区:")
print(source_region_labels) # 检查 df0 中的地区
```

</details>

````out
地区:
['Asia', 'Africa', 'Europe', 'Americas', 'Oceania']
````

<details class="fold"><summary>代码</summary>

```python
##############################################################################
## 定义字典，用于存储地区颜色

region_colors = {
    'Africa': '#6B3A09',  # 棕色
    'Asia': '#7FA709',  # 绿色
    'Americas': '#EC6C92', # 粉色
    'Oceania': '#F5DA29',  # 黄色
    'Europe': '#85D6D5',  # 蓝色
}

# 这些十六进制颜色由 Nichols（无日期）的配色生成器生成，
# 以便提高色盲人群的可见性。

##############################################################################
## 根据地区定义节点颜色

node_colors = []  # 创建空列表，用于存储节点颜色

# 使用 for 循环将节点颜色加入列表
for label in node_labels:
    if label in source_region_labels:
        node_colors.append(region_colors[label])

    elif label in source_subregion_labels:
        # 获取对应地区
        region = to_subregion_value.loc[label,'source_region']
        node_colors.append(region_colors[region])

    else: # 如果标签为 'World'
        node_colors.append('silver')

##############################################################################
## 定义带透明度的链接颜色
import matplotlib.colors as c  # 用于创建 RGBA 格式的浅色

## 定义字符串，用于存储 RGBA 格式的浅色链接颜色
faint_Africa = 'rgba'+str(c.to_rgba(region_colors['Africa'], 0.5))
faint_Asia = 'rgba'+str(c.to_rgba(region_colors['Asia'], 0.5))
faint_Americas = 'rgba'+str(c.to_rgba(region_colors['Americas'], 0.5))
faint_Oceania = 'rgba'+str(c.to_rgba(region_colors['Oceania'], 0.5))
faint_Europe = 'rgba'+str(c.to_rgba(region_colors['Europe'], 0.5))

# 0.5: alpha=0.5，表示颜色透明度为 50%

##############################################################################
## 定义字典，用于按地区存储浅色链接颜色
faint_region_colors = {
    'Africa': faint_Africa,  # 浅棕色
    'Asia': faint_Asia,  # 浅绿色
    'Americas': faint_Americas,  # 浅粉色
    'Oceania': faint_Oceania,  # 浅黄色
    'Europe': faint_Europe,  # 浅蓝色
}

##############################################################################
## 根据地区定义链接颜色
link_colors = []  # 创建空列表，用于存储链接颜色

# 使用 for 循环将链接颜色加入列表
for source, target in zip(sources, targets):
    if node_labels[source] in source_region_labels:
        link_colors.append(faint_region_colors[node_labels[source]])

    elif node_labels[target] in source_region_labels:
        link_colors.append(faint_region_colors[node_labels[target]])

##############################################################################
# 检查节点颜色数量是否与节点数量一致
print('节点颜色数量 == 节点数量?')
print(len(node_colors) == len(nodes))

# 检查链接颜色数量是否与链接数量一致
print('链接颜色数量 == 链接数量?')
print(len(link_colors) == len(sources) == len(targets) == len(values))
```

</details>

````out
节点颜色数量 == 节点数量?
True
链接颜色数量 == 链接数量?
True
````

#### 绘制桑基图 {#绘制桑基图}

<details class="fold"><summary>代码</summary>

```python
##############################################################################
import plotly.graph_objects as go  # 用于创建桑基图

## 通过 go.Sankey() 函数创建 Sankey 对象，用于存储桑基图数据

sankey_data = go.Sankey(   # 定义变量，用于存储桑基图数据
    # 定义节点
    node = dict(
        label = node_labels,  # 节点标签
        color = node_colors,  # 节点颜色
        pad = 30,  # 节点之间的水平距离
        thickness = 20,  # 节点厚度
        line = {'color':'black','width':0.5},  # 节点轮廓样式
    ),

    # 定义链接
    link = dict(
        source = sources,  # 来源节点在 node_labels 中的索引
        target = targets,  # 目标节点在 node_labels 中的索引
        value = values,  # 链接数值
        color = link_colors, # 链接颜色
    )
)

##############################################################################
# 通过 go.Figure() 函数创建 Figure 对象，用于存储桑基图数据
fig1 = go.Figure(sankey_data)

# 更新图形布局
fig1.update_layout(
    # width = 800, height = 600,
    margin = dict(t=60, b=24, l=20, r=20),  # 边距
    title_text = '''
        各地区平均旅游签证费用桑基图
    ''',
    title_x = 0.5, title_y = 0.95,  # 标题位置
    font = {'style':'italic'},      # 图形字体样式
)
    #【.update_layout()】
    # 该方法用于更新图形布局，
    # 包括尺寸、标题、字体等（Plotly, 2024b）。

# fig1.show(config = {"responsive": True})      # 显示桑基图
fig1.show()      # 显示桑基图

    #【renderer】
    # 该参数用于指定渲染图形时使用的渲染器（Plotly, 2024b），
    # 其中 'notebook' 指 Jupyter notebook。

    # 本项目使用带 Jupyter 扩展的 Visual Studio Code 编辑并导出为 HTML 文件。
    # 在这种情况下，renderer='notebook' 对 Visual Studio Code 中的图形显示
    # 和导出的 HTML 文件有效。不过，该参数在 Jupyter 的输出单元格中
    # 似乎无法正常显示图形（但对导出的 HTML 文件有效）。
```

</details>

<figure id="fig-sankey"><div>

<div class="outhtml"><div>                            <div id="a3673461-1682-4d97-97aa-23a1012dc200" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("a3673461-1682-4d97-97aa-23a1012dc200")) {                    Plotly.newPlot(                        "a3673461-1682-4d97-97aa-23a1012dc200",                        [{"link":{"color":["rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.4196078431372549, 0.22745098039215686, 0.03529411764705882, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.9254901960784314, 0.4235294117647059, 0.5725490196078431, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.4196078431372549, 0.22745098039215686, 0.03529411764705882, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.9254901960784314, 0.4235294117647059, 0.5725490196078431, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.9254901960784314, 0.4235294117647059, 0.5725490196078431, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.4196078431372549, 0.22745098039215686, 0.03529411764705882, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)"],"source":[0,0,0,0,0,1,2,3,1,4,5,3,3,4,1,1,3,2,5,5,1,5],"target":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22],"value":[244.68864582547047,109.63453231805599,91.4386698438249,67.4338084090766,129.65787943521013,58.798402622682744,52.096573148697594,25.686382833663792,48.5868679872714,35.82588366744395,24.235721094736842,17.958424176911656,28.707008410359283,31.607924741632655,44.72967524698301,37.42232191786667,19.086854422890173,57.5379591693584,36.29696432100313,33.04363579950187,55.15137805066667,36.0815582199683]},"node":{"color":["silver","#7FA709","#6B3A09","#85D6D5","#EC6C92","#F5DA29","#7FA709","#6B3A09","#85D6D5","#7FA709","#EC6C92","#F5DA29","#85D6D5","#85D6D5","#EC6C92","#7FA709","#7FA709","#85D6D5","#6B3A09","#F5DA29","#F5DA29","#7FA709","#F5DA29"],"label":["World","Asia","Africa","Europe","Americas","Oceania","Southern Asia","Sub-Saharan Africa","Southern Europe","Western Asia","Latin America and the Caribbean","Australia and New Zealand","Western Europe","Eastern Europe","Northern America","South-eastern Asia","Eastern Asia","Northern Europe","Northern Africa","Melanesia","Micronesia","Central Asia","Polynesia"],"line":{"color":"black","width":0.5},"pad":30,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"margin":{"t":60,"b":24,"l":20,"r":20},"title":{"text":"\n        \u5404\u5730\u533a\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\u6851\u57fa\u56fe\n    ","x":0.5,"y":0.95},"font":{"style":"italic"}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('a3673461-1682-4d97-97aa-23a1012dc200');
var x = new MutationObserver(function (mutations, observer) {{
        var display = window.getComputedStyle(gd).display;
        if (!display || display === 'none') {{
            console.log([gd, 'removed!']);
            Plotly.purge(gd);
            observer.disconnect();
        }}
}});
// Listen for the removal of the full notebook cells
var notebookContainer = gd.closest('#notebook-container');
if (notebookContainer) {{
    x.observe(notebookContainer, {childList: true});
}}
// Listen for the clearing of the current output cell
var outputEl = gd.closest('.output');
if (outputEl) {{
    x.observe(outputEl, {childList: true});
}}
                        })                };                });            </script>        </div></div>

</div>
<figcaption>图 1：各地区平均旅游签证费用桑基图</figcaption></figure>

如上所示，[图 1](#fig-sankey) 展示了全球各地区（如亚洲、欧洲、非洲）到其对应子地区（如东亚、北欧）的平均旅游签证费用流向。从各地区到子地区的链接宽度代表每个子地区（作为签证申请来源地）各国的平均旅游签证费用，而左侧从"世界"节点到各地区节点的链接宽度则为其对应子地区链接的总和。总体而言，该桑基图（[图 1](#fig-sankey)）展示了全球旅游签证费用的流向分布。

<figure id="fig-sankey-sorted"><img src="files/fig2-sankey-sorted.png" alt="各地区平均旅游签证费用桑基图（已排序）" loading="lazy"><figcaption>图 2：各地区平均旅游签证费用桑基图（已排序）</figcaption></figure>

此外，[图 2](#fig-sankey-sorted) 提供了经手动按链接值（平均旅游签证费用）对子地区节点排序后的同一桑基图，以便更直观地解读各地区签证费用之间的差距。如 [图 2](#fig-sankey-sorted) 所示，属于亚洲和非洲的子地区呈现出显著更大的流量，反映出其较高的平均旅游签证费用。相比之下，欧洲、澳大利亚与新西兰以及北美洲的流量较小，说明这些地区的平均旅游签证费用较低。在亚洲内部，南亚地区费用最高，而东亚最低；类似地，西欧在欧洲各子地区中费用最低。

总体而言，[图 1](#fig-sankey) 和 [图 2](#fig-sankey-sorted) 揭示了不同地区国家在出境能力方面的潜在不平等。这一差距将在下一节的条形图（[图 3](#fig-bar-visa-cost) 和 [图 4](#fig-bar-daily-income)）中进一步呈现。

### 条形图 {#条形图}

#### 数据聚合 {#数据聚合}

<details class="fold"><summary>代码</summary>

```python
import plotly.express as px  # 用于创建 Plotly 交互式图表

# 聚合数据，用于绘制条形图
bar_agg = df.groupby('source_subregion').agg(
    {
    'source_region':'first', # 各子地区所属地区
    'tourist_visa':'mean',   # 平均旅游签证费用
    'tourist_perdailyincome':'mean', # 按日收入折算的平均旅游签证费用
    }
).reset_index()  # 重置索引，使 'source_subregion' 成为普通列

#【.reset_index()】
# 该方法用于重置聚合后 DataFrame 的索引，
# 将所有列放回单层索引结构中（Pandas, 2024c）。
# 也就是说，将自动生成的索引（'source_subregion'）转换为普通列。
```

</details>

#### 绘制条形图 {#绘制条形图}

<details class="fold"><summary>代码</summary>

```python
# 创建条形图，展示各子地区的平均旅游签证费用

fig2 = px.bar(
    bar_agg, x = 'tourist_visa', y = 'source_subregion',
    labels = {  # 指定 x 轴和 y 轴标签
        'tourist_visa':'平均旅游签证费用（美元）',
        'source_subregion':'子地区',
    },
    color = 'source_region',  # 按地区分组，并使用不同颜色显示条形
    color_discrete_map = region_colors  # 指定颜色（前文已定义）
)

# 更新图形布局属性
fig2.update_layout(
    # width=800, height=480,
    margin = dict(t = 90, b = 10),    # 上下边距
    title_text='各子地区平均旅游签证费用',
    title_x = 0.5, title_y = 0.95,    # 标题位置
    titlefont = {'style': 'italic'},  # 标题字体样式
    yaxis = {'categoryorder': 'total ascending'}, # 按数值升序排序
    legend = {
        'title':'地区',
        'orientation': 'h',  # 水平图例
        'xanchor': 'right',
        'yanchor': 'bottom',
        'x': 1, 'y': 1,
    },
)

# fig2.show(config = {"responsive": True}) # 显示图形
fig2.show() # 显示图形
```

</details>

<figure id="fig-bar-visa-cost"><div>

<div class="outhtml"><div>                            <div id="3176aa58-c75b-414c-a3de-f4b71a61f6a1" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("3176aa58-c75b-414c-a3de-f4b71a61f6a1")) {                    Plotly.newPlot(                        "3176aa58-c75b-414c-a3de-f4b71a61f6a1",                        [{"alignmentgroup":"True","hovertemplate":"source_region=Oceania\u003cbr\u003e\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09=%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Oceania","marker":{"color":"#F5DA29","pattern":{"shape":""}},"name":"Oceania","offsetgroup":"Oceania","orientation":"h","showlegend":true,"textposition":"auto","x":[24.235721094736842,36.29696432100313,33.04363579950187,36.0815582199683],"xaxis":"x","y":["Australia and New Zealand","Melanesia","Micronesia","Polynesia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Asia\u003cbr\u003e\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09=%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Asia","marker":{"color":"#7FA709","pattern":{"shape":""}},"name":"Asia","offsetgroup":"Asia","orientation":"h","showlegend":true,"textposition":"auto","x":[55.15137805066667,37.42232191786667,44.72967524698301,58.798402622682744,48.5868679872714],"xaxis":"x","y":["Central Asia","Eastern Asia","South-eastern Asia","Southern Asia","Western Asia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Europe\u003cbr\u003e\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09=%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Europe","marker":{"color":"#85D6D5","pattern":{"shape":""}},"name":"Europe","offsetgroup":"Europe","orientation":"h","showlegend":true,"textposition":"auto","x":[28.707008410359283,19.086854422890173,25.686382833663792,17.958424176911656],"xaxis":"x","y":["Eastern Europe","Northern Europe","Southern Europe","Western Europe"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Americas\u003cbr\u003e\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09=%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Americas","marker":{"color":"#EC6C92","pattern":{"shape":""}},"name":"Americas","offsetgroup":"Americas","orientation":"h","showlegend":true,"textposition":"auto","x":[35.82588366744395,31.607924741632655],"xaxis":"x","y":["Latin America and the Caribbean","Northern America"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Africa\u003cbr\u003e\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09=%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Africa","marker":{"color":"#6B3A09","pattern":{"shape":""}},"name":"Africa","offsetgroup":"Africa","orientation":"h","showlegend":true,"textposition":"auto","x":[57.5379591693584,52.096573148697594],"xaxis":"x","y":["Northern Africa","Sub-Saharan Africa"],"yaxis":"y","type":"bar"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"xaxis":{"anchor":"y","domain":[0.0,1.0],"title":{"text":"\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09"}},"yaxis":{"anchor":"x","domain":[0.0,1.0],"title":{"text":"\u5b50\u5730\u533a"},"categoryorder":"total ascending"},"legend":{"title":{"text":"\u5730\u533a"},"tracegroupgap":0,"orientation":"h","xanchor":"right","yanchor":"bottom","x":1,"y":1},"barmode":"relative","margin":{"t":90,"b":10},"title":{"font":{"style":"italic"},"text":"\u5404\u5b50\u5730\u533a\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528","x":0.5,"y":0.95}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('3176aa58-c75b-414c-a3de-f4b71a61f6a1');
var x = new MutationObserver(function (mutations, observer) {{
        var display = window.getComputedStyle(gd).display;
        if (!display || display === 'none') {{
            console.log([gd, 'removed!']);
            Plotly.purge(gd);
            observer.disconnect();
        }}
}});
// Listen for the removal of the full notebook cells
var notebookContainer = gd.closest('#notebook-container');
if (notebookContainer) {{
    x.observe(notebookContainer, {childList: true});
}}
// Listen for the clearing of the current output cell
var outputEl = gd.closest('.output');
if (outputEl) {{
    x.observe(outputEl, {childList: true});
}}
                        })                };                });            </script>        </div></div>

</div>
<figcaption>图 3：各子地区平均旅游签证费用条形图</figcaption></figure>

[图 3](#fig-bar-visa-cost) 与 [图 1](#fig-sankey) 和 [图 2](#fig-sankey-sorted) 呈现了相同的数据，即各地区（在 [图 3](#fig-bar-visa-cost) 中仅显示子地区）按大洲分色的平均旅游签证费用。相比于桑基图，条形图能更清晰地展示数值差异，因为条形长度比链接宽度更易于区分，这也与 Wilke (Wilke, 2019, 6) 的建议一致——条形图更适合呈现数值量的变化。由 [图 1](#fig-sankey)、[图 2](#fig-sankey-sorted) 和 [图 3](#fig-bar-visa-cost) 可以推断：来自欧洲等发达地区的公民出境所需支付的签证费用较少，而来自南亚、北非等欠发达地区的公民则需支付更高的签证费用。然而，为了反映签证费用的真实负担，另一变量 'tourist_perdailyincome'（详见[附录](#appendix)）被引入，以各国平均日收入为基准衡量签证的实际可负担性 (Recchi et al., 2021, p. 4)。

<details class="fold"><summary>代码</summary>

```python
# 创建条形图，展示各子地区按日收入折算的平均旅游签证费用，
# 即各子地区国家居民负担旅游签证所需的平均工作天数。

fig3 = px.bar(
    bar_agg, x = 'tourist_perdailyincome', y = 'source_subregion',
    labels = dict( # 指定 x 轴和 y 轴标签
        tourist_perdailyincome = '''
            负担旅游签证所需平均工作天数（天）
        ''',
        source_subregion = '子地区',
    ),
    color = 'source_region', # 按地区分组，并使用不同颜色显示
    color_discrete_map = region_colors # 指定颜色（前文已定义）
)

# 更新图形布局属性
fig3.update_layout(
    # width=800, height=480,
    margin = dict(t = 90, b = 10),    # 上下边距
    title_text='''
        各子地区负担旅游签证所需平均工作天数
    ''',
    title_x = 0.5, title_y = 0.95,    # 标题位置
    titlefont = {'style': 'italic'},  # 标题字体样式
    yaxis = {'categoryorder': 'total ascending'}, # 按数值升序排序
    legend = {
        'title':'地区',
        'orientation': 'h',  # 水平图例
        'xanchor': 'right',
        'yanchor': 'bottom',
        'x': 1, 'y': 1,
    },
)

# fig3.show(config = {"responsive": True}) # 显示图形
fig3.show() # 显示图形
```

</details>

<figure id="fig-bar-daily-income"><div>

<div class="outhtml"><div>                            <div id="9e3d5855-dabb-4bc0-9599-ce8d154e2e55" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("9e3d5855-dabb-4bc0-9599-ce8d154e2e55")) {                    Plotly.newPlot(                        "9e3d5855-dabb-4bc0-9599-ce8d154e2e55",                        [{"alignmentgroup":"True","hovertemplate":"source_region=Oceania\u003cbr\u003e\n            \u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\uff08\u5929\uff09\n        =%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Oceania","marker":{"color":"#F5DA29","pattern":{"shape":""}},"name":"Oceania","offsetgroup":"Oceania","orientation":"h","showlegend":true,"textposition":"auto","x":[0.2005039853274854,4.824704894733542,2.379314977336239,2.8599373613061223],"xaxis":"x","y":["Australia and New Zealand","Melanesia","Micronesia","Polynesia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Asia\u003cbr\u003e\n            \u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\uff08\u5929\uff09\n        =%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Asia","marker":{"color":"#7FA709","pattern":{"shape":""}},"name":"Asia","offsetgroup":"Asia","orientation":"h","showlegend":true,"textposition":"auto","x":[10.526927707266667,1.4475253045704082,6.955030501311658,14.32067324713263,3.4152695338872587],"xaxis":"x","y":["Central Asia","Eastern Asia","South-eastern Asia","Southern Asia","Western Asia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Europe\u003cbr\u003e\n            \u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\uff08\u5929\uff09\n        =%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Europe","marker":{"color":"#85D6D5","pattern":{"shape":""}},"name":"Europe","offsetgroup":"Europe","orientation":"h","showlegend":true,"textposition":"auto","x":[1.947290187408982,0.23116511986179192,1.193155269769527,0.13552216956567656],"xaxis":"x","y":["Eastern Europe","Northern Europe","Southern Europe","Western Europe"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Americas\u003cbr\u003e\n            \u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\uff08\u5929\uff09\n        =%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Americas","marker":{"color":"#EC6C92","pattern":{"shape":""}},"name":"Americas","offsetgroup":"Americas","orientation":"h","showlegend":true,"textposition":"auto","x":[2.8964374789487386,0.18767488490864553],"xaxis":"x","y":["Latin America and the Caribbean","Northern America"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Africa\u003cbr\u003e\n            \u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\uff08\u5929\uff09\n        =%{x}\u003cbr\u003e\u5b50\u5730\u533a=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Africa","marker":{"color":"#6B3A09","pattern":{"shape":""}},"name":"Africa","offsetgroup":"Africa","orientation":"h","showlegend":true,"textposition":"auto","x":[6.391340773939092,21.853693975094313],"xaxis":"x","y":["Northern Africa","Sub-Saharan Africa"],"yaxis":"y","type":"bar"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"xaxis":{"anchor":"y","domain":[0.0,1.0],"title":{"text":"\n            \u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\uff08\u5929\uff09\n        "}},"yaxis":{"anchor":"x","domain":[0.0,1.0],"title":{"text":"\u5b50\u5730\u533a"},"categoryorder":"total ascending"},"legend":{"title":{"text":"\u5730\u533a"},"tracegroupgap":0,"orientation":"h","xanchor":"right","yanchor":"bottom","x":1,"y":1},"barmode":"relative","margin":{"t":90,"b":10},"title":{"font":{"style":"italic"},"text":"\n        \u5404\u5b50\u5730\u533a\u8d1f\u62c5\u65c5\u6e38\u7b7e\u8bc1\u6240\u9700\u5e73\u5747\u5de5\u4f5c\u5929\u6570\n    ","x":0.5,"y":0.95}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('9e3d5855-dabb-4bc0-9599-ce8d154e2e55');
var x = new MutationObserver(function (mutations, observer) {{
        var display = window.getComputedStyle(gd).display;
        if (!display || display === 'none') {{
            console.log([gd, 'removed!']);
            Plotly.purge(gd);
            observer.disconnect();
        }}
}});
// Listen for the removal of the full notebook cells
var notebookContainer = gd.closest('#notebook-container');
if (notebookContainer) {{
    x.observe(notebookContainer, {childList: true});
}}
// Listen for the clearing of the current output cell
var outputEl = gd.closest('.output');
if (outputEl) {{
    x.observe(outputEl, {childList: true});
}}
                        })                };                });            </script>        </div></div>

</div>
<figcaption>图 4：各子地区负担旅游签证所需平均工作天数</figcaption></figure>

如 [图 4](#fig-bar-daily-income) 所示，以日收入为基准的平均旅游签证费用（即负担旅游签证所需的平均工作天数）在各地区之间的差距更为悬殊，揭示了一个全球性的悖论：越贫穷的国家，其公民出境所需支付的签证费用反而越高。

### 等值线地图 {#等值线地图}

#### 数据聚合 {#数据聚合}

<details class="fold"><summary>代码</summary>

```python
# 聚合数据，用于绘制等值线地图
choro_agg = (
    df.groupby('source')
    .agg({
        'source_iso3': 'first',
        'tourist_visa': 'mean',
    })
    .sort_values('tourist_visa', ascending=False)
    .reset_index()
)

#【.sort_values()】
# 该方法用于按 'tourist_visa' 列对聚合后的 DataFrame 进行排序，
# 此处为降序排序（ascending=False）（Pandas, 2024d）。

#【.reset_index()】
# 重置索引，使 'source_iso3' 成为普通列
```

</details>

#### 绘制等值线地图 {#绘制等值线地图}

<details class="fold"><summary>代码</summary>

```python
# 创建等值线地图，展示各国平均旅游签证费用
fig4 = px.choropleth(
    choro_agg,
    locations = 'source_iso3', # 地理位置标识符
    locationmode = 'ISO-3', # 国家代码
    color = 'tourist_visa', # 按旅游签证费用设置地图颜色
    hover_name = 'source', # 悬停显示：地区名称
    hover_data = 'tourist_visa', # 悬停显示：数据
    color_continuous_scale = 'aggrnyl', # 等值线地图色标
)

# 更新图形布局属性
fig4.update_layout(
    # width = 800, height = 500,
    title = '各国平均旅游签证费用等值线地图',
    margin = dict(t = 50, b = 0),
    title_x = 0.5, title_y = 0.95,  # 标题位置
    title_font = {'style':'italic'},  # 标题字体样式
    coloraxis = dict(
        colorbar = dict(  # 指定色条属性
            orientation = 'h',  # 色条方向：水平
            title = '平均旅游签证费用（美元）', # 色条标题
            xanchor = 'right', x = 1,
            yanchor = 'top', y = 1,
            len = 0.8, thickness = 16,  # 色条长度和厚度
        ),
    ),
)

# fig4.show(config = {"responsive": True}) # 显示图形
fig4.show() # 显示图形
```

</details>

<figure id="fig-choropleth"><div>

<div class="outhtml"><div>                            <div id="b16b9d83-7167-44a8-a308-fe7bd70f9cb8" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("b16b9d83-7167-44a8-a308-fe7bd70f9cb8")) {                    Plotly.newPlot(                        "b16b9d83-7167-44a8-a308-fe7bd70f9cb8",                        [{"coloraxis":"coloraxis","customdata":[[65.9276664979021],[65.40733548055556],[65.05316881388889],[64.79622436944445],[63.77694006344827],[62.99756247659574],[62.93291248413793],[62.7579199260274],[62.154668820833336],[62.033983144520555],[61.592168820833336],[61.55474033020134],[60.93360484383562],[60.615919373793105],[60.35319128513513],[59.94285143287671],[59.84252591292517],[59.80669004666666],[59.42915280273972],[59.3538103369863],[59.11929938648648],[59.002097341496594],[58.81137625986395],[58.769234994520545],[58.7224615554054],[58.36694803513513],[58.13425370993377],[57.9199199260274],[57.902704034437086],[57.7040152794702],[57.51466877006803],[57.46437539466667],[57.139495401333335],[57.135388727999995],[56.60559679215686],[56.38870871466667],[56.371042061333334],[56.35583494026846],[56.27657353197279],[56.22205539466666],[56.18076019084967],[56.17024639466667],[56.052535586184206],[56.03562623624161],[56.017708727999995],[56.00314835986394],[55.71537538133334],[55.43623887631579],[55.11616314899329],[55.075114610596025],[54.968405505426354],[54.96507391633987],[54.94965384275862],[54.70652557181208],[54.56729960592105],[54.377719937179485],[54.21939802818792],[54.12763837142857],[53.949061650331124],[53.58826454967742],[53.293432511258274],[53.170833176623375],[53.15682780129032],[52.93146352051282],[52.8593695821192],[52.843346402649004],[52.64885915714286],[52.507117132894734],[52.423589091612904],[52.15512290326797],[52.132066097435896],[51.83443705194805],[51.240330774172186],[50.80492407272727],[49.699722048],[49.682736907894736],[49.56725361419355],[49.33511313856209],[49.10814717536232],[49.00630465263158],[49.00231935906432],[48.973008676821195],[48.173705227096775],[47.83113018717948],[47.79082237553957],[47.478862974834435],[47.42158642987013],[47.22103993797468],[47.12310589090909],[46.397939057861635],[45.99319183670886],[45.83755466578947],[45.614892317419354],[45.523356368354435],[45.42134393032258],[45.3026686875817],[45.2160784089172],[44.940782],[44.89231167225806],[44.58257558881119],[44.271207110256405],[43.993234655345915],[42.848626306382975],[41.95710454615384],[41.526814001212124],[41.47689450429448],[41.26661062236025],[40.44673273205128],[40.413530638216564],[40.345435913207545],[39.434703164779876],[39.10287055897436],[38.97715916477988],[35.70901763647799],[35.6831769325],[34.95486834906832],[34.888731504402514],[34.66619944567901],[34.51202693875],[34.50785376666666],[34.43669757267081],[34.09911992049689],[33.169827988819875],[31.860284105625],[31.735373020125785],[31.523928720731707],[31.44408940125],[31.375903743558283],[31.360993252469136],[31.105331100621115],[30.75810126832298],[30.60958904109589],[30.53941294601227],[30.14520186181818],[30.005772934939756],[29.79444354237288],[29.670270184146343],[29.41393096909091],[29.285634971597634],[29.24493441840491],[29.07949881717791],[28.911879191411042],[28.420477482926827],[28.389325934523807],[27.246531989156626],[27.14499581939394],[26.981453092682923],[26.911816607831327],[26.88438975878788],[26.268038458536584],[26.022737267701864],[25.945868951497005],[25.87998986347305],[25.5264928754491],[25.520504851497005],[24.492107689411768],[24.449296148502995],[24.434848883529412],[24.37612459631902],[24.261587041420118],[23.982315739534883],[22.582107689411764],[22.398561352380952],[22.354972392941175],[21.404232953216372],[20.917645432183907],[20.899828353757226],[20.883816394186045],[20.78422141734104],[20.720637602312138],[20.714328918713452],[20.55878789132948],[20.46630234219653],[20.430794868965517],[20.342060647058823],[20.300408751162788],[19.82473112183908],[19.814001771264365],[19.550408751162788],[19.04746485406977],[18.714857255491328],[18.707358521637428],[18.509599455172413],[18.416687820930232],[18.413652500574713],[18.398116029714284],[18.39115783352601],[18.31403760115607],[18.251143670520232],[18.250386235632185],[18.159024742528736],[18.131042226589596],[17.922949741040462],[17.587689625433526],[17.56276650117647],[17.39115783352601],[17.258578277647057],[16.474074074074075],[0.0],[null]],"geo":"geo","hovertemplate":"\u003cb\u003e%{hovertext}\u003c\u002fb\u003e\u003cbr\u003e\u003cbr\u003esource_iso3=%{location}\u003cbr\u003etourist_visa=%{z}\u003cextra\u003e\u003c\u002fextra\u003e","hovertext":["Somalia","Afghanistan","Eritrea","Pakistan","Ethiopia","Iraq","Korea (Democratic People's Republic of)","Nepal","Palestine","Sudan","Syrian Arab Republic","Bangladesh","Lebanon","Djibouti","Libya","Iran (Islamic Republic of)","Yemen","Haiti","Congo (Democratic Republic of the)","Congo","Burundi","Comoros","Turkmenistan","Bhutan","Algeria","Chad","Timor-Leste","Jordan","Egypt","Cuba","Angola","Central African Republic","Sao Tome and Principe","Madagascar","Nigeria","Tajikistan","Cameroon","Viet Nam","Lao People's Democratic Republic","Mauritania","Guinea-Bissau","Myanmar","Liberia","Equatorial Guinea","Cambodia","Sri Lanka","Uzbekistan","Guinea","Gabon","Mongolia","Cayman Islands","Togo","Armenia","Rwanda","Dominican Republic","Morocco","Kyrgyzstan","Senegal","Mozambique","C\u00c3\u00b4te d'Ivoire","Philippines","Benin","Niger","Burkina Faso","Indonesia","China","Tunisia","Azerbaijan","Mali","Belarus","Cabo Verde","India","Saudi Arabia","Kazakhstan","Oman","Bolivia (Plurinational State of)","Thailand","Suriname","Turks and Caicos Islands","Bahrain","Namibia","Maldives","Zimbabwe","Ghana","Virgin Islands (British)","Kenya","Qatar","Guyana","Kuwait","Sierra Leone","Lesotho","Uganda","Tanzania","Gambia","Botswana","Eswatini","Malawi","Ecuador","Papua New Guinea","Bermuda","Zambia","Jamaica","Niue","Belize","Tonga","Russian Federation","Turkey","Macedonia (the former Yugoslav Republic of)","Fiji","South Africa","Albania","Georgia","Moldova (Republic of)","Bosnia and Herzegovina","Palau","Ukraine","Colombia","Honduras","Marshall Islands","Nicaragua","Guatemala","Micronesia (Federated States of)","El Salvador","Panama","Nauru","Macao","Croatia","Solomon Islands","Venezuela (Bolivarian Republic of)","Samoa","Cyprus","Serbia","Paraguay","Dominica","Peru","United States of America","Tuvalu","Costa Rica","United Arab Emirates","Kiribati","Vanuatu","Gibraltar","Antigua and Barbuda","Uruguay","Saint Lucia","Trinidad and Tobago","Seychelles","Mexico","Mauritius","Saint Vincent and the Grenadines","Israel","Argentina","Barbados","Saint Kitts and Nevis","Bahamas","Australia","Chile","Hong Kong","Brunei Darussalam","Brazil","New Zealand","Canada","Andorra","Korea (Republic of)","Bulgaria","Romania","Latvia","Hungary","Lithuania","Estonia","Poland","Slovenia","Greece","Japan","Malaysia","Slovakia","Czechia","Malta","United Kingdom of Great Britain and Northern Ireland","Italy","Iceland","San Marino","Netherlands","Austria","France","Belgium","Spain","Denmark","Portugal","Finland","Luxembourg","Sweden","Ireland","Norway","Switzerland","Germany","Singapore","Liechtenstein","Liechteinstein","Liechtenstrin"],"locationmode":"ISO-3","locations":["SOM","AFG","ERI","PAK","ETH","IRQ","PRK","NPL","PSE","SDN","SYR","BGD","LBN","DJI","LBY","IRN","YEM","HTI","COD","COG","BDI","COM","TKM","BTN","DZA","TCD","TLS","JOR","EGY","CUB","AGO","CAF","STP","MDG","NGA","TJK","CMR","VNM","LAO","MRT","GNB","MMR","LBR","GNQ","KHM","LKA","UZB","GIN","GAB","MNG","CYM","TGO","ARM","RWA","DOM","MAR","KGZ","SEN","MOZ","CIV","PHL","BEN","NER","BFA","IDN","CHN","TUN","AZE","MLI","BLR","CPV","IND","SAU","KAZ","OMN","BOL","THA","SUR","TCA","BHR","NAM","MDV","ZWE","GHA","VGB","KEN","QAT","GUY","KWT","SLE","LSO","UGA","TZA","GMB","BWA","SWZ","MWI","ECU","PNG","BMU","ZMB","JAM","NIU","BLZ","TON","RUS","TUR","MKD","FJI","ZAF","ALB","GEO","MDA","BIH","PLW","UKR","COL","HND","MHL","NIC","GTM","FSM","SLV","PAN","NRU","MAC","HRV","SLB","VEN","WSM","CYP","SRB","PRY","DMA","PER","USA","TUV","CRI","ARE","KIR","VUT","GIB","ATG","URY","LCA","TTO","SYC","MEX","MUS","VCT","ISR","ARG","BRB","KNA","BHS","AUS","CHL","HKG","BRN","BRA","NZL","CAN","AND","KOR","BGR","ROU","LVA","HUN","LTU","EST","POL","SVN","GRC","JPN","MYS","SVK","CZE","MLT","GBR","ITA","ISL","SMR","NLD","AUT","FRA","BEL","ESP","DNK","PRT","FIN","LUX","SWE","IRL","NOR","CHE","DEU","SGP","LIE","LIE","LIE"],"name":"","z":[65.9276664979021,65.40733548055556,65.05316881388889,64.79622436944445,63.77694006344827,62.99756247659574,62.93291248413793,62.7579199260274,62.154668820833336,62.033983144520555,61.592168820833336,61.55474033020134,60.93360484383562,60.615919373793105,60.35319128513513,59.94285143287671,59.84252591292517,59.80669004666666,59.42915280273972,59.3538103369863,59.11929938648648,59.002097341496594,58.81137625986395,58.769234994520545,58.7224615554054,58.36694803513513,58.13425370993377,57.9199199260274,57.902704034437086,57.7040152794702,57.51466877006803,57.46437539466667,57.139495401333335,57.135388727999995,56.60559679215686,56.38870871466667,56.371042061333334,56.35583494026846,56.27657353197279,56.22205539466666,56.18076019084967,56.17024639466667,56.052535586184206,56.03562623624161,56.017708727999995,56.00314835986394,55.71537538133334,55.43623887631579,55.11616314899329,55.075114610596025,54.968405505426354,54.96507391633987,54.94965384275862,54.70652557181208,54.56729960592105,54.377719937179485,54.21939802818792,54.12763837142857,53.949061650331124,53.58826454967742,53.293432511258274,53.170833176623375,53.15682780129032,52.93146352051282,52.8593695821192,52.843346402649004,52.64885915714286,52.507117132894734,52.423589091612904,52.15512290326797,52.132066097435896,51.83443705194805,51.240330774172186,50.80492407272727,49.699722048,49.682736907894736,49.56725361419355,49.33511313856209,49.10814717536232,49.00630465263158,49.00231935906432,48.973008676821195,48.173705227096775,47.83113018717948,47.79082237553957,47.478862974834435,47.42158642987013,47.22103993797468,47.12310589090909,46.397939057861635,45.99319183670886,45.83755466578947,45.614892317419354,45.523356368354435,45.42134393032258,45.3026686875817,45.2160784089172,44.940782,44.89231167225806,44.58257558881119,44.271207110256405,43.993234655345915,42.848626306382975,41.95710454615384,41.526814001212124,41.47689450429448,41.26661062236025,40.44673273205128,40.413530638216564,40.345435913207545,39.434703164779876,39.10287055897436,38.97715916477988,35.70901763647799,35.6831769325,34.95486834906832,34.888731504402514,34.66619944567901,34.51202693875,34.50785376666666,34.43669757267081,34.09911992049689,33.169827988819875,31.860284105625,31.735373020125785,31.523928720731707,31.44408940125,31.375903743558283,31.360993252469136,31.105331100621115,30.75810126832298,30.60958904109589,30.53941294601227,30.14520186181818,30.005772934939756,29.79444354237288,29.670270184146343,29.41393096909091,29.285634971597634,29.24493441840491,29.07949881717791,28.911879191411042,28.420477482926827,28.389325934523807,27.246531989156626,27.14499581939394,26.981453092682923,26.911816607831327,26.88438975878788,26.268038458536584,26.022737267701864,25.945868951497005,25.87998986347305,25.5264928754491,25.520504851497005,24.492107689411768,24.449296148502995,24.434848883529412,24.37612459631902,24.261587041420118,23.982315739534883,22.582107689411764,22.398561352380952,22.354972392941175,21.404232953216372,20.917645432183907,20.899828353757226,20.883816394186045,20.78422141734104,20.720637602312138,20.714328918713452,20.55878789132948,20.46630234219653,20.430794868965517,20.342060647058823,20.300408751162788,19.82473112183908,19.814001771264365,19.550408751162788,19.04746485406977,18.714857255491328,18.707358521637428,18.509599455172413,18.416687820930232,18.413652500574713,18.398116029714284,18.39115783352601,18.31403760115607,18.251143670520232,18.250386235632185,18.159024742528736,18.131042226589596,17.922949741040462,17.587689625433526,17.56276650117647,17.39115783352601,17.258578277647057,16.474074074074075,0.0,null],"type":"choropleth"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"geo":{"domain":{"x":[0.0,1.0],"y":[0.0,1.0]},"center":{}},"coloraxis":{"colorbar":{"title":{"text":"\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\uff08\u7f8e\u5143\uff09"},"orientation":"h","xanchor":"right","x":1,"yanchor":"top","y":1,"len":0.8,"thickness":16},"colorscale":[[0.0,"rgb(36, 86, 104)"],[0.16666666666666666,"rgb(15, 114, 121)"],[0.3333333333333333,"rgb(13, 143, 129)"],[0.5,"rgb(57, 171, 126)"],[0.6666666666666666,"rgb(110, 197, 116)"],[0.8333333333333334,"rgb(169, 220, 103)"],[1.0,"rgb(237, 239, 93)"]]},"legend":{"tracegroupgap":0},"margin":{"t":50,"b":0},"title":{"text":"\u5404\u56fd\u5e73\u5747\u65c5\u6e38\u7b7e\u8bc1\u8d39\u7528\u7b49\u503c\u7ebf\u5730\u56fe","x":0.5,"y":0.95,"font":{"style":"italic"}}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('b16b9d83-7167-44a8-a308-fe7bd70f9cb8');
var x = new MutationObserver(function (mutations, observer) {{
        var display = window.getComputedStyle(gd).display;
        if (!display || display === 'none') {{
            console.log([gd, 'removed!']);
            Plotly.purge(gd);
            observer.disconnect();
        }}
}});
// Listen for the removal of the full notebook cells
var notebookContainer = gd.closest('#notebook-container');
if (notebookContainer) {{
    x.observe(notebookContainer, {childList: true});
}}
// Listen for the clearing of the current output cell
var outputEl = gd.closest('.output');
if (outputEl) {{
    x.observe(outputEl, {childList: true});
}}
                        })                };                });            </script>        </div></div>

</div>
<figcaption>图 5：各国平均旅游签证费用等值线地图</figcaption></figure>

进一步地，将分析粒度从子地区细化到国家层面可以获得更多洞见。[图 5](#fig-choropleth) 通过连续色标直观呈现了全球各国平均旅游签证费用的分布情况。根据 Wilke (2019) [p. 173] 的观点，在等值线地图中，深色背景区域通常比浅色背景区域在网页上具有更好的可视性，因此 [图 5](#fig-choropleth) 采用了深色背景的配色方案，颜色随数值增大而逐渐变浅 (Plotly, 2024)。

## 反思与改进空间 {#反思与改进空间}

本项目仍有改进余地。例如，项目仅讨论了旅游签证这一类别；纳入其他签证类型将有助于深入了解签证费用的细微差异。此外，等值线地图（[图 5](#fig-choropleth)）的色条可以采用分箱式连续色标加以优化，因为连续色标在辨识具体色值并与地图区域对应方面较为困难 (Wilke, 2019, pp. 174–175)。

## 结论 {#结论}

综上所述，本项目对全球不同地区的旅游签证费用数据进行了可视化与分析，揭示了一个悖论性的全球现象：一个国家越富裕，其公民出境所需支付的签证费用反而越低。

## 参考文献 {#参考文献 .unnumbered}

<div class="refs">
<div id="ref-plotlyColorscales" class="csl-entry" role="listitem">
Plotly. (2024). <em>Built-in continuous color scales in
<span>Python</span></em>. <a
href="https://plotly.com/python/builtin-colorscales/">https://plotly.com/python/builtin-colorscales/</a>
</div>
<div id="ref-recchi2020" class="csl-entry" role="listitem">
Recchi, E. et al. (2020). <em>Global <span>Visa</span> <span>Cost</span>
dataset</em>. <a
href="https://doi.org/10.5281/zenodo.4572529">https://doi.org/10.5281/zenodo.4572529</a>
</div>
<div id="ref-recchi2021" class="csl-entry" role="listitem">
Recchi, E. et al. (2021). The global visa cost divide: <span>How</span>
and why the price for travel permits varies worldwide. <em>Political
Geography</em>, <em>86</em>(4). <a
href="https://doi.org/10.1016/j.polgeo.2021.102350">https://doi.org/10.1016/j.polgeo.2021.102350</a>
</div>
<div id="ref-wilke2019" class="csl-entry" role="listitem">
Wilke, C. O. (2019). <em>Fundamentals of data visualization:
<span>A</span> primer on making informative and compelling figures</em>.
O’Reilly Media.
</div>
</div>

## 附录：数据集信息 {#appendix .unnumbered}

**本附录包含本项目所用数据集（全球签证费用数据集 v1.1）的补充信息，包括数据集介绍及各变量的详细说明。**

### 全球签证费用数据集 {#全球签证费用数据集 .unnumbered}

全球签证费用数据集由欧洲大学学院移民政策中心的研究人员创建，提供了 2019 年各国家对之间七类签证费用的全面数据，主要通过手动从官方政府网站和领事馆收集。

签证费用按以下类别编码（单位：美元）：旅游、学生、商务、工作、家庭团聚、过境及其他目的。

对于无法通过英语、法语、西班牙语、阿拉伯语、意大利语或俄语获取信息的国家，使用了翻译网站从该国主要语言中获取相关信息。

由于缺乏进入其领土的旅行信息，巴勒斯坦和阿拉伯叙利亚共和国等国家未被编入数据集。部分国家因其签证政策和签证要求信息难以获取，需进行第二轮核查。对于许多国家对，虽有签证政策信息，但无实际签证费用说明。例如，大洋洲的瑙鲁需要特别费力地搜索才能找到一份 2014 年 1 月的官方移民法规文件，其中列出了签证类别和费用，而该信息在任何其他官方在线渠道上均未出现。对于数据集中无法获取信息的国家对，引入缺失值。

### 变量说明 {#变量说明 .unnumbered}

#### 变量：国家与地区 {#变量-国家与地区 .unnumbered}

这些变量表示来源国和目的国的国家与地区，其中"地区"指国家所在的大洲，"子地区"指大洲内的次级区域。

> **source：** 来源国\
> **target：** 目的国\
> **source_iso3：** 来源国 ISO3 代码\
> **target_iso3：** 目的国 ISO3 代码

> **source_region：** 来源国所在的世界地区\
> **target_region：** 目的国所在的世界地区\
> **source_subregion：** 来源国所在的世界子地区\
> **target_subregion：** 目的国所在的世界子地区

*注：地区与子地区基于联合国 M.49 地理方案。*

#### 变量：前往目的国的签证费用 {#变量-前往目的国的签证费用 .unnumbered}

这些变量为目的国基于其官方签证政策与要求向来源国收取的 2019 年签证费用，以美元计。

> **tourist_visa：** 旅游签证费用（美元）\
> **student_visa：** 学生签证费用（美元）\
> **business_visa：** 商务签证费用（美元）\
> **work_visa：** 工作签证费用（美元）\
> **family_reunification_visa：** 家庭团聚签证费用（美元）\
> **transit_visa：** 过境签证费用（美元）\
> **other_motives_visa：** 其他目的签证费用（美元）

#### 变量：负担签证费用所需平均工作天数 {#变量-负担签证费用所需平均工作天数 .unnumbered}

这些变量估算来源国居民平均需要工作多少天才能负担前往目的国的签证费用，以天为单位。

> **tourist_perdailyincome：** 旅游签证费用（以平均日收入为单位）\
> **student_perdailyincome：** 学生签证费用（以平均日收入为单位）\
> **business_perdailyincome：** 商务签证费用（以平均日收入为单位）\
> **work_perdailyincome：** 工作签证费用（以平均日收入为单位）\
> **family_perdailyincome：** 家庭团聚签证费用（以平均日收入为单位）\
> **transit_perdailyincome：** 过境签证费用（以平均日收入为单位）\
> **other_perdailyincome：** 其他目的签证费用（以平均日收入为单位）

*注：作者使用人均国民总收入（GNI per capita）作为各国居民平均收入的近似值，以计算签证的实际成本水平。人均 GNI 数据来自世界银行（2019），可在以下链接获取：[https://data.worldbank.org/indicator/NY.GNP.PCAP.CD](https://data.worldbank.org/indicator/NY.GNP.PCAP.CD) 。*

#### 变量：与前一版本相比的更新情况 {#变量-与前一版本相比的更新情况 .unnumbered}

该变量记录与上一版本数据集相比的更新内容。

> **updated：** 若该值在 2020 年 11 月从 1.0 版更新至 1.1 版时被添加或修改，则标记为 1。

*注：1.1 版相比 1.0 版的更新包括数据修正、多国补充数据以及新增 'updated' 变量以追踪变更。本项目仅使用更新版本（1.1 版）的数据集。*
