---
title: 桑基图与网络图
date: '2024-12-05'
description: 使用 Plotly、Pyvis 与 NetworkX 绘制桑基图与网络图。
tags:
- Python
- Plotly
- 可视化
- 桑基图
- 网络图
aliases:
- /tutorials/sankey-and-network/
libs:
- plotly-py
---

<details class="fold"><summary>环境与版本</summary>

```python
python==3.12
pandas==2.2.2
plotly==5.24.1
matplotlib==3.9.x
pyvis==0.3.2
networkx==3.3
```

</details>

## 桑基图 {#桑基图}

### 什么是桑基图 {#什么是桑基图}

**桑基图（Sankey diagram）** 是一种特定类型的流程图，分支宽度对应数据流量大小，用于展示能量、金钱或材料的转移。因 1898 年 Matthew Henry Phineas Riall Sankey 绘制的"蒸汽机的能源效率图"而得名 [(百度百科)](https://baike.baidu.com/item/%E6%A1%91%E5%9F%BA%E5%9B%BE/10773057)。

桑基图由**节点 (node)** 和**链接 (link)** 构成。节点代表流程中的阶段或实体；链接表示节点间的资源流动，通常是有向的，从**源节点（source node）**指向**目标节点（target node）**。链接的**宽度**代表流量大小，颜色可区分不同阶段或类别。起始与结束流量守恒，各阶段分支宽度之和相等。

**例 1：** 下图 [图 1](#fig-worker-month-expense) 展示了打工人月度开销的流向，从"总费用"节点流向各具体项目节点。

<figure id="fig-worker-month-expense"><img src="files/fig1-worker-month-expense.gif" alt="打工人月度开销桑基图" loading="lazy"><figcaption>图 1：打工人月度开销桑基图</figcaption></figure>

[(图片来源: Peter, 2021)](https://blog.csdn.net/qq_25443541/article/details/118278484)

**例 2：** 下图 [图 2](#fig-electricity-usage) 展示了家中电能的流向：最左侧为总电能，中间为各房间，右侧为各电器；链接宽度代表流量，颜色区分电器类型。

<figure id="fig-electricity-usage"><img src="files/fig2-electricity-usage.png" alt="家中电力流向桑基图" loading="lazy"><figcaption>图 2：家中电力流向桑基图</figcaption></figure>

[(图片来源: PPCexpo, Example #2)](https://ppcexpo.com/blog/energy-flow-diagram)

**例 3：** 下图 [图 3](#fig-store-orders) 展示了购物网站订单分类：从总订单出发，按产品大类、细分类、品牌逐级展开；链接宽度代表订单数量，颜色区分商品大类。

<figure id="fig-store-orders"><img src="files/fig3-store-orders.png" alt="购物网站订单分类桑基图" loading="lazy"><figcaption>图 3：购物网站订单分类桑基图</figcaption></figure>

[(图片来源: ChartExpo, Example #5)](https://chartexpo.com/blog/sankey-diagram-in-excel#)

### Plotly Graph Object {#plotly-graph-object}

此前学习使用了 `plotly.express`——Plotly 的高级接口，可通过简洁函数绘制基础图表。绘制桑基图需要使用更底层的接口 `plotly.graph_objects`。

> **低级接口（Low-Level Interface）**：提供基本函数，直接操作底层数据，需要编写较多代码。\
> **高级接口（High-Level Interface）**：提供高度整合的函数，使用方便但灵活性较低。\
> 例如，`matplotlib.pyplot` 是 Matplotlib 的高级接口（`plt.hist()`），而引入底层的 `matplotlib` 模块才能访问 `mpl.axes.Axes()` 等函数。

```python
# 通过低级接口接入 plotly 库，命名为 go
import plotly.graph_objects as go
```

### 函数和类 {#函数和类}

我们将使用 `go.Sankey()` 储存桑基图信息，再用 `go.Figure()` 将其绘制出来。严格来说，`go.Sankey()` 是一个**类（class）** 的 **构造函数 (constructor)**，调用它会创建一个储存桑基图数据的对象；`go.Figure()` 同理。

Python 中常用术语的对应关系见 [表 1](#tbl-terminology)：

<p class="tblcap" id="tbl-terminology">表 1：Python 术语对应关系（注：<code>pd</code>、<code>go</code> 是库接口，<code>df</code> 是具体对象）</p>

| 概念 | 关联概念 | 示例 |
|:------:|:---------:|:------|
| 函数 (function) | 参数 (parameter) | <code>pd.read_csv(<wbr>encoding='utf-8')</code> |
| 对象 (object) | 方法 (method) | `df.sample(size=10)` |
| 类 (class) | 属性 (property) | `go.Sankey(node=..., link=...)` |
| 对象 (object) | 属性 (attribute) | `df.columns` |

### 字典 {#字典}

**字典 (dict)** 是 Python 中以 **键值对 (key-value)** 形式存储数据的数据结构，有三种常见的创建方式：

```python
# 方法1
d1 = {'a': 1, 'b': 2, 'c': 3}  # key 必须加引号

# 方法2
d2 = dict(a=1, b=2, c=3)  # 无需加引号

# 方法3
keys = ['a', 'b', 'c']  # 分别定义 key 和 value
values = [1, 2, 3]
d3 = dict(zip(keys, values))  # 用 zip() 打包, 再用 dict() 转换成字典

print(d1)
print(d2)
print(d3)
```

````out
{'a': 1, 'b': 2, 'c': 3}
{'a': 1, 'b': 2, 'c': 3}
{'a': 1, 'b': 2, 'c': 3}
````

**列表与字典的主要区别：**

- 列表有序，元素可重复，按位置 (index，从 0 开始) 查找元素。
- 字典无序，关键字不可重复 (值可以重复)，按关键字查找值。

```python
# 例: 动物与叫声
animal_with_sound = {'猫': '喵喵喵', '狗': '汪汪汪', '鸭': '嘎嘎嘎'}
sound = ['喵喵喵', '汪汪汪', '嘎嘎嘎']
```

```python
# 列表: 按位置序号(索引)查找元素
sound[0]
```

````out
'喵喵喵'
````

```python
# 字典：按关键字查找值 (注: 字典无序, 不能用索引查找)
animal_with_sound['猫']
```

````out
'喵喵喵'
````

### 绘制桑基图 {#绘制桑基图}

参考资料：

> [Plotly 桑基图官方教程](https://plotly.com/python/sankey-diagram/)\
> [plotly.graph_objects.Sankey() 文档](https://plotly.com/python-api-reference/generated/plotly.graph_objects.Sankey.html)

#### 构建桑基图对象 {#构建桑基图对象}

**第一步:** 用 `go.Sankey()` 创建桑基图对象。节点命名中 A/B/C 代表三个阶段，数字代表同一阶段内的不同节点。

```python
# go.Sankey() 函数的参数配置

sankey_data = go.Sankey(   # 定义 sankey_data 变量

    ##########################################################################
    # 节点 (node) 
    node = dict(

        # 节点标签
        label = ['A1','A2','B1','B2','C1','C2'], 
        
        # 节点颜色: 和节点标签一一对应
        color = [
            'yellow', 'yellow', 'tomato', 'tomato', 
            'cornflowerblue', 'cornflowerblue',
        ],

        # 节点间距 (padding) 和粗细 (单位: px)
        pad = 30,
        thickness = 20,

        # 节点外框线
        line = dict(
            color = 'black', # 外框线颜色
            width = 5,       # 外框线宽度 (单位: px)
        )
    ),

    ##########################################################################
    # 链接 (link)
    link = dict(
        
        # 源节点: 节点标签 (label) 列表中对应的索引
        source = [0, 1, 0, 2, 3, 3], 

        # 目标节点: 节点标签 (label) 列表中对应的索引
        target = [2, 3, 3, 4, 4, 5],

        # 链接流量大小: 与源节点和目标节点列表对应
        value = [8, 4, 2, 8, 4, 2],

        # 链接颜色: 和上面对应
        color = [
            'sandybrown', 'sandybrown', 'sandybrown', 
            'thistle', 'thistle', 'thistle',
        ],

        # 链接箭头长度: 从源节点指向目标节点 (默认为0, 即没有箭头)
        arrowlen = 15 
    )
)

##############################################################################
# 查看 sankey_data 的数据类型
print('数据类型:\n', type(sankey_data),'\n')

# 查看 sankey_data 的内容
print('内容:\n', sankey_data)
```

````out
数据类型:
 <class 'plotly.graph_objs._sankey.Sankey'> 

内容:
 Sankey({
    'link': {'arrowlen': 15,
             'color': [sandybrown, sandybrown, sandybrown, thistle, thistle,
                       thistle],
             'source': [0, 1, 0, 2, 3, 3],
             'target': [2, 3, 3, 4, 4, 5],
             'value': [8, 4, 2, 8, 4, 2]},
    'node': {'color': [yellow, yellow, tomato, tomato, cornflowerblue,
                       cornflowerblue],
             'label': [A1, A2, B1, B2, C1, C2],
             'line': {'color': 'black', 'width': 5},
             'pad': 30,
             'thickness': 20}
})
````

从输出结果可见, `sankey_data` 是一个 Plotly Sankey 对象，参数以字典形式多重嵌套储存。

构建 Sankey 对象时需要注意的是, 源节点和目标节点列表中的值是节点标签列表中对应节点的索引 (index), 而非节点名称本身。比如, `source = [0, 1, 0, 2, 3, 3]` 中的 `0` 代表第一个节点 'A1'，`1` 代表第二个节点 'A2'，以此类推。因此, 在构建数据时需要确保索引与节点标签列表中的顺序一致，否则会导致链接指向错误的节点。

#### 绘制图像 {#绘制图像}

**第二步：** 用 `go.Figure()` 绘制图像：

```python
# 绘制图像
fig = go.Figure(sankey_data)

# 更新布局
fig.update_layout(
    height=400,
    title_text='示例桑基图',
    title_x=0.5, title_y=0.95, # 标题位置
    margin=dict(
        l=60, r=60, t=60, b=20,
    ),
    font={'style': 'italic'},
)

# 展示图像
# fig.show(renderer='notebook')  # if use VS Code or Jupyter, use this line
fig.show()
```

<figure id="fig-sankey-sample"><div>

<div class="outhtml"><div>                            <div id="69fe5c69-4b1b-475e-96bb-3e5f9ddee44e" class="plotly-graph-div" style="height:400px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("69fe5c69-4b1b-475e-96bb-3e5f9ddee44e")) {                    Plotly.newPlot(                        "69fe5c69-4b1b-475e-96bb-3e5f9ddee44e",                        [{"link":{"arrowlen":15,"color":["sandybrown","sandybrown","sandybrown","thistle","thistle","thistle"],"source":[0,1,0,2,3,3],"target":[2,3,3,4,4,5],"value":[8,4,2,8,4,2]},"node":{"color":["yellow","yellow","tomato","tomato","cornflowerblue","cornflowerblue"],"label":["A1","A2","B1","B2","C1","C2"],"line":{"color":"black","width":5},"pad":30,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"title":{"text":"\u793a\u4f8b\u6851\u57fa\u56fe","x":0.5,"y":0.95},"margin":{"l":60,"r":60,"t":60,"b":20},"font":{"style":"italic"},"height":400},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('69fe5c69-4b1b-475e-96bb-3e5f9ddee44e');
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
<figcaption>图 4：示例桑基图</figcaption></figure>

如 [图 4](#fig-sankey-sample) 所示, A/B/C 代表三个阶段, 数字代表同一阶段内的不同节点。链接宽度代表流量大小, 颜色区分不同阶段或类别。

#### 预定义变量 {#预定义变量}

随着节点增加，索引管理变得困难。为此，可以定义字典来实现 **通过节点名称查找对应索引** ，以便更直观地构建数据:

```python
# 定义列表变量储存节点名称
node_names = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

# 通过 range(len()) 生成与节点对应的索引列表
node_ids = range(len(node_names))

# 构建 名称-索引 字典
nodes = dict(zip(node_names, node_ids))
```

```python
nodes['B2']  # 通过节点名称查找对应索引
```

````out
3
````

这样就可以通过名称来查找 **源节点** 和 **目标节点** 在 **节点标签列表** 中的索引。

与此同时，对于很长的参数，可以 **先定义变量再填入函数**，使代码更清晰、易维护。以下代码重绘与上文 [图 4](#fig-sankey-sample) 所示相同的桑基图：

```python
##############################################################################
# 节点 (node) 参数所需值

# 定义节点颜色
node_colors = [
    'yellow', 'yellow', 'tomato', 'tomato',
    'cornflowerblue', 'cornflowerblue',
]

# 定义整个节点 (node) 参数
node_definition = dict(
    pad=15,
    thickness=20,
    line=dict(color='black', width=5),
    label=node_names,   # 使用上文创建的节点名称变量
    color=node_colors,  # 使用刚刚定义的节点颜色变量
)

##############################################################################
# 链接 (link) 参数所需值

# 通过节点名称查找索引来定义源节点和目标节点
sources = [
    nodes['A1'], nodes['A1'], nodes['A2'],
    nodes['B1'], nodes['B2'], nodes['B2'],
]
targets = [
    nodes['B1'], nodes['B2'], nodes['B2'],
    nodes['C1'], nodes['C1'], nodes['C2'],
]

# 定义链接流量大小和颜色
values = [8, 4, 2, 8, 4, 2]
link_colors = [
    'sandybrown', 'sandybrown', 'sandybrown',
    'thistle', 'thistle', 'thistle',
]

# 定义整个链接 (link) 参数
link_definition = dict(
    source=sources,
    target=targets,
    value=values,
    color=link_colors,
    arrowlen=15,
)

##############################################################################
# 绘制桑基图

# 把之前定义的 node_definition 和 link_definition 直接填入函数
fig = go.Figure(
    go.Sankey(
        node = node_definition,
        link = link_definition,
    )
)

# 更新布局
fig.update_layout(
    height=400,
    title_text='示例桑基图 - 重绘版',
    title_x=0.5, title_y=0.95,
    margin=dict(
        l=60, r=60, t=60, b=20,
    ),
    font={'style': 'italic'},
)
fig.show() # 展示图表
```

<figure id="fig-sankey-sample-new"><div>

<div class="outhtml"><div>                            <div id="e1a6ec31-96fb-45fe-b56a-a5c10b98eec0" class="plotly-graph-div" style="height:400px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("e1a6ec31-96fb-45fe-b56a-a5c10b98eec0")) {                    Plotly.newPlot(                        "e1a6ec31-96fb-45fe-b56a-a5c10b98eec0",                        [{"link":{"arrowlen":15,"color":["sandybrown","sandybrown","sandybrown","thistle","thistle","thistle"],"source":[0,0,1,2,3,3],"target":[2,3,3,4,4,5],"value":[8,4,2,8,4,2]},"node":{"color":["yellow","yellow","tomato","tomato","cornflowerblue","cornflowerblue"],"label":["A1","A2","B1","B2","C1","C2"],"line":{"color":"black","width":5},"pad":15,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"title":{"text":"\u793a\u4f8b\u6851\u57fa\u56fe - \u91cd\u7ed8\u7248","x":0.5,"y":0.95},"margin":{"l":60,"r":60,"t":60,"b":20},"font":{"style":"italic"},"height":400},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('e1a6ec31-96fb-45fe-b56a-a5c10b98eec0');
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
<figcaption>图 5：示例桑基图 - 重绘版</figcaption></figure>

重绘结果与原图相同。但将数据定义为变量后，修改数据时只需调整变量值，让代码更清晰，便于维护。

#### 修改颜色透明度 {#修改颜色透明度}

**修改链接颜色的透明度**，可以使用 RGBA 值代替颜色名称字符串。RGBA 格式为 `(red, green, blue, alpha)`，其中 `alpha` 表示不透明度（0 完全透明，1 完全不透明）。`"sandybrown"` 和 `"thistle"` 均为 CSS 预设颜色名称，可通过 [w3schools CSS Colors](https://www.w3schools.com/cssref/css_colors.php) 或 [Matplotlib 颜色表](https://matplotlib.org/stable/gallery/color/named_colors.html) 查阅。

```python
# 引入库用于处理 RGBA 值
import matplotlib.colors as c
```

```python
# 使用 c.to_rgba() 查找颜色 RGB 值并设置 alpha 值
c.to_rgba('sandybrown', 0.5)
```

````out
(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)
````

Plotly 支持使用 `'rgba(r, g, b, a)'` 格式的字符串来指定 RGBA 格式的颜色。

```python
# 定义字符串储存透明色的 RGBA 值
faint_sandybrown = 'rgba' + str(c.to_rgba('sandybrown', 0.5)) # 加号用于连接字符串
faint_thistle = 'rgba' + str(c.to_rgba('thistle', 0.5)) 

# 查看字符串
print(faint_sandybrown)
print(faint_thistle)
```

````out
rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)
rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)
````

```python
# 重新定义链接颜色
link_colors = [
    faint_sandybrown, faint_sandybrown, faint_sandybrown,
    faint_thistle, faint_thistle, faint_thistle,
]

# 更新图表
fig.update_traces(link_color=link_colors)

fig.update_layout(
    height=400,
    title_text='示例桑基图 - 链接透明度 50% 版',
    title_x=0.5, title_y=0.95,
    margin=dict(
        l=60, r=60, t=60, b=20,
    ),
    font={'style': 'italic'},
)
fig.show()
```

<figure id="fig-sankey-sample-faint"><div>

<div class="outhtml"><div>                            <div id="2193dd26-0000-461c-b693-beb315d0e299" class="plotly-graph-div" style="height:400px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("2193dd26-0000-461c-b693-beb315d0e299")) {                    Plotly.newPlot(                        "2193dd26-0000-461c-b693-beb315d0e299",                        [{"link":{"arrowlen":15,"color":["rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)","rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)","rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)","rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)","rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)","rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)"],"source":[0,0,1,2,3,3],"target":[2,3,3,4,4,5],"value":[8,4,2,8,4,2]},"node":{"color":["yellow","yellow","tomato","tomato","cornflowerblue","cornflowerblue"],"label":["A1","A2","B1","B2","C1","C2"],"line":{"color":"black","width":5},"pad":15,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"title":{"text":"\u793a\u4f8b\u6851\u57fa\u56fe - \u94fe\u63a5\u900f\u660e\u5ea6 50% \u7248","x":0.5,"y":0.95},"margin":{"l":60,"r":60,"t":60,"b":20},"font":{"style":"italic"},"height":400},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('2193dd26-0000-461c-b693-beb315d0e299');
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
<figcaption>图 6：示例桑基图 - 链接透明度 50% 版</figcaption></figure>

## 网络图 {#网络图}

### 网络图和桑基图的异同 {#网络图和桑基图的异同}

桑基图和网络图均用于可视化关系数据，但侧重点不同，详见 [表 2](#tbl-sankey-network)：

<p class="tblcap" id="tbl-sankey-network">表 2：桑基图与网络图对比</p>

| 特征 | 桑基图 | 网络图 |
|:------:|:--------:|:--------:|
| 主要用途 | 展示资源流动量 | 展示节点间连接关系 |
| 节点含义 | 流程阶段或实体 | 个体（如某一用户） |
| 连接名称 | 链接 (link) | 边 (edge) |
| 连接方向 | 有向（源→目标） | 可有向或无向 |
| 连接宽度 | 代表流量大小 | 无宽度区分 |
| 关键特征 | 层级化、流量守恒 | 连接强度与关系距离 |
| 应用示例 | 能量分布、成本分配 | 社交网络、计算机网络 |

### 绘制网络图 {#绘制网络图}

使用 `pyvis` 前需先安装（含 networkx）。

```python
pip install pyvis
```

本地环境（Jupyter）安装后可复用；Google Colab 的虚拟环境仅对当前文件有效，新建文件需重新安装。

```python
# 引入库用于绘制网络图
from pyvis.network import Network
import networkx as nx
```

**第一步：用 networkx 创建网络关系**

```python
# 创建一个 边无向 的 空网格关系对象
gx = nx.Graph()
# 注: 也可用 nx.MultiDiGraph() 创建有向空网络
```

```python
# 在空网络 gx 里添加节点和边
gx.add_edge('a', 'b')  # 从 'a' 指向 'b' 的边
gx.add_edge('b', 'd')
gx.add_edge('c', 'e')
gx.add_edge('e', 'a')
gx.add_edge('c', 'd')
```

**第二步：用 pyvis 输出可交互网络图**

```python
# 创建空的可交互网络图对象
gp = Network()

# 从 gx 里读取网络关系
gp.from_nx(gx)

# 输出为单独的 html 文件
gp.show('net.html', notebook=False)
# notebook=False let the fig not be rendered in Jupyter output cell
# only use True when you are using Jupyter & browser
```

输出的的独立 HTML 文件会保存在当前目录下 ([查看源码和文件](https://github.com/Pinn32/pinn32.github.io/tree/main/zh/tutorials/sankey-and-network))。在 Colab 中可在左侧文件栏看到，如 [图 7](#fig-colab) 所示。下载后用浏览器打开，效果见 [图 8](#fig-network-sample)。

<figure id="fig-colab"><img src="files/fig6-colab.png" alt="输出的 html 文件自动储存在 Colab 文件中" loading="lazy"><figcaption>图 7：输出的 html 文件自动储存在 Colab 文件中</figcaption></figure>

<figure id="fig-network-sample" style="max-width:60%"><img src="files/fig7-network-sample.gif" alt="网络图 html 输出结果演示（gif 动图）" loading="lazy"><figcaption>图 8：网络图 html 输出结果演示（gif 动图）</figcaption></figure>

```python
print(gp.nodes[0])    # 查看第一个节点（index 为 0）的信息
```

````out
{'color': '#97c2fc', 'size': 10, 'id': 'a', 'label': 'a', 'shape': 'dot'}
````

**手动修改节点属性:**

```python
# 修改节点属性
gp.nodes[0]['color'] = 'red' # 颜色
gp.nodes[0]['size'] = 20     # 大小

# 修改后的文件重新命名，避免覆盖原文件
gp.show('net-modified.html', notebook=False)
```

修改后效果见 [图 9](#fig-network-sample-modified)：

<figure id="fig-network-sample-modified" style="max-width:50%"><img src="files/fig8-network-sample-modified.png" alt="修改后的网络图" loading="lazy"><figcaption>图 9：修改后的网络图</figcaption></figure>

### 在输出块中显示网络图 {#在输出块中显示网络图}

在输出块中渲染可交互网络图的方法可以参见[这篇博客](/zh/blogs/2025-10-07-fix-network-diagram/)。下面展示了其中适应性最强的方法：无需外部文件或依赖，即可在任何环境中渲染网络图。

<details class="fold"><summary>代码</summary>

```python
from IPython.display import HTML, display

# 保存网络图的 html 代码
html = gp.generate_html()

# 格式化：只使用双引号
html_formatted = html.replace("'",'"')

# 定义 iframe 标签
iframe_start = """
<iframe
sandbox='allow-scripts allow-forms'
style='display:block; margin:0px; width:100%; aspect-ratio:3/2;'
frameborder='0'
srcdoc='
"""
iframe_end = " '></iframe> "

# 用 iframe 标签包裹格式化后的 html 代码
html_wrapped = iframe_start + html_formatted + iframe_end

# 显示
display(HTML(html_wrapped))
```

</details>

<div class="outhtml"><iframe
sandbox='allow-scripts allow-forms'
style='display:block; margin:0px; width:100%; aspect-ratio:3/2;'
frameborder='0'
srcdoc='
<html>
    <head>
        <meta charset="utf-8">
            <script src="/pages/zh/tutorials/2024-12-05-sankey-and-network/lib/bindings/utils.js"></script>
            <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/dist/vis-network.min.css" integrity="sha512-WgxfT5LWjfszlPHXRmBWHkV2eceiWTOBvrKCNbdgDYTHrT2AeLCGbF4sZlZw3UMN3WtL0tGUoIAKsu8mllg/XA==" crossorigin="anonymous" referrerpolicy="no-referrer" />
            <script src="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/vis-network.min.js" integrity="sha512-LnvoEWDFrqGHlHmDD2101OrLcbsfkrzoSpvtSQtxK3RMnRV0eOkhhBN2dXHKRrUU8p2DGRTk35n4O8nWSVe1mQ==" crossorigin="anonymous" referrerpolicy="no-referrer"></script>
<center>
<h1></h1>
</center>
<!-- <link rel="stylesheet" href="../node_modules/vis/dist/vis.min.css" type="text/css" />
<script type="text/javascript" src="../node_modules/vis/dist/vis.js"> </script>-->
        <link
          href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta3/dist/css/bootstrap.min.css"
          rel="stylesheet"
          integrity="sha384-eOJMYsd53ii+scO/bJGFsiCZc+5NDVN2yr8+0RDqr0Ql0h+rP48ckxlpbzKgwra6"
          crossorigin="anonymous"
        />
        <script
          src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta3/dist/js/bootstrap.bundle.min.js"
          integrity="sha384-JEW9xMcG8R+pH31jmWH6WWP0WintQrMb4s7ZOdauHnUtxwoG2vI5DkLtS3qm9Ekf"
          crossorigin="anonymous"
        ></script>
        <center>
          <h1></h1>
        </center>
        <style type="text/css">
             #mynetwork {
                 width: 100%;
                 height: 600px;
                 background-color: #ffffff;
                 border: 1px solid lightgray;
                 position: relative;
                 float: left;
             }
        </style>
    </head>
    <body>
        <div class="card" style="width: 100%">
            <div id="mynetwork" class="card-body"></div>
        </div>
        <script type="text/javascript">
              // initialize global variables.
              var edges;
              var nodes;
              var allNodes;
              var allEdges;
              var nodeColors;
              var originalNodes;
              var network;
              var container;
              var options, data;
              var filter = {
                  item : "",
                  property : "",
                  value : []
              };
              // This method is responsible for drawing the graph, returns the drawn network
              function drawGraph() {
                  var container = document.getElementById("mynetwork");
                  // parsing and collecting nodes and edges from the python
                  nodes = new vis.DataSet([{"color": "red", "id": "a", "label": "a", "shape": "dot", "size": 20}, {"color": "#97c2fc", "id": "b", "label": "b", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "e", "label": "e", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "d", "label": "d", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "c", "label": "c", "shape": "dot", "size": 10}]);
                  edges = new vis.DataSet([{"from": "a", "to": "b", "width": 1}, {"from": "a", "to": "e", "width": 1}, {"from": "b", "to": "d", "width": 1}, {"from": "d", "to": "c", "width": 1}, {"from": "c", "to": "e", "width": 1}]);
                  nodeColors = {};
                  allNodes = nodes.get({ returnType: "Object" });
                  for (nodeId in allNodes) {
                    nodeColors[nodeId] = allNodes[nodeId].color;
                  }
                  allEdges = edges.get({ returnType: "Object" });
                  // adding nodes and edges to the graph
                  data = {nodes: nodes, edges: edges};
                  var options = {
    "configure": {
        "enabled": false
    },
    "edges": {
        "color": {
            "inherit": true
        },
        "smooth": {
            "enabled": true,
            "type": "dynamic"
        }
    },
    "interaction": {
        "dragNodes": true,
        "hideEdgesOnDrag": false,
        "hideNodesOnDrag": false
    },
    "physics": {
        "enabled": true,
        "stabilization": {
            "enabled": true,
            "fit": true,
            "iterations": 1000,
            "onlyDynamicEdges": false,
            "updateInterval": 50
        }
    }
};
                  network = new vis.Network(container, data, options);
                  return network;
              }
              drawGraph();
        </script>
    </body>
</html> '></iframe> </div>

### 从文件中读取网络关系 {#从文件中读取网络关系}

除手动创建外，也可从 CSV 文件读取网络关系数据。以下示例使用 beer and curry 推文数据 [(查看源文件)](https://github.com/Pinn32/pinn32.github.io/blob/main/src/data/beer-and-curry.csv): 原贴主艾特了其他用户，构成从原贴主 (源节点) 指向被艾特用户 (目标节点) 的有向边。

```python
###############################################################################
# 数据预处理

# 引入 pandas 库来处理 csv 文件
import pandas as pd

# 读取 csv 文件
path = '../../../src/data/beer-and-curry.csv'
df = pd.read_csv(path)

# 去除无艾特的行
df.dropna(subset='mentions', inplace=True)

###############################################################################
# 创建网络关系

# 创建有向空网络
gx1 = nx.MultiDiGraph()

# 定义循环, 遍历所有节点
for i in df.index:
    user = df.loc[i, 'user']              # 获取用户作为源节点
    mentions = df.loc[i, 'mentions']      # 获取一篇帖子里的所有艾特对象
    mentions = mentions.replace(' ', '')  # 移除空格
    mentions = mentions.split('@')        # 按 '@' 分隔不同艾特对象
    mentions.pop(0)                       # 分隔后首个元素为空字符, 去除

    for mention in mentions:
        gx1.add_edge(user, mention)       # 添加所有节点和边

###############################################################################
# 绘制网络图

gp1 = Network()   # 新建一个空网络图
gp1.from_nx(gx1)  # 存入把网络关系
gp1.show('net-from-csv.html', notebook=False)  # 输出 html 文件
```

输出的网络图较复杂，渲染需 1～2 分钟，请勿在此期间关闭浏览器。整体预览见 [图 10](#fig-network-overview)，细节见 [图 11](#fig-network-detail)。

<figure id="fig-network-overview"><img src="files/fig9-network-overview.png" alt="社交网络图：整体预览" loading="lazy"><figcaption>图 10：社交网络图：整体预览</figcaption></figure>

<figure id="fig-network-detail"><img src="files/fig10-network-detail.png" alt="社交网络图：细节预览" loading="lazy"><figcaption>图 11：社交网络图：细节预览</figcaption></figure>

网络图可用于研究社交网络，发现强/弱连接与高影响力用户，以及分析潜在的信息茧房 (information cocoon) 或 echo chamber 现象。
