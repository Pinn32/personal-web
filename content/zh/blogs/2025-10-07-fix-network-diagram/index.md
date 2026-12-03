---
title: 在 Google Colab 中显示网络关系图
date: '2025-10-07'
description: 让 Pyvis 网络关系图同时在 Colab 和导出的 HTML 中正常显示，且不依赖外部文件。
tags:
- Python
- 可视化
- 教程
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260712235818208.webp
aliases:
- /blogs/fix-network-diagram/
---

## 问题 {#问题}
要想实现让 Pyvis 网络关系图同时在 Google Colab 内部和从 Notebook 导出的 HTML 中正常显示，且不依赖单独的 `net.html` 文件或其他外部依赖，常见的几种显示方法都无法同时满足这些场景。

## 解决 {#解决}
调用 `Network()` 时不传入任何参数，手动生成关系图的 HTML，再通过 `srcdoc` 属性将其包进一个 iframe。由于 `srcdoc` 的值以单引号界定，需先把生成的 HTML 中的单引号全部替换为双引号。

该方法在 Notebook 能渲染的各种环境下都有效：Jupyter、Colab [^1]、导出的 HTML [^2]，乃至 VS Code。

[^1]: **IPYNB 文件：**[在 Colab 中查看演示文件](https://drive.google.com/file/d/15vy8hmaq_3KK-T9p-TdeNfxfmwPP9V30/view?usp=sharing) 或 <a href="files/network-test.ipynb" download>下载文件</a>

[^2]: **HTML 文件：**[在浏览器中查看演示文件](/pages/zh/blogs/2025-10-07-fix-network-diagram/files/network-test.html) 或 <a href="/pages/zh/blogs/2025-10-07-fix-network-diagram/files/network-test.html" download>下载文件</a>

```python
# 创建一个空的网络关系图
gp = Network()  # 不指定任何参数
# 将网络关系添加到关系图中
gp.from_nx(gx)

# 获取关系图的完整 HTML 代码
html = gp.generate_html()
# 格式化：仅使用双引号
html_formatted = html.replace("'", '"')

# 定义 iframe 标签
iframe_start = """
<iframe
style='display:block; margin:0px; width:100%; height:600px'
frameborder='0'
srcdoc='
"""
iframe_end = " '></iframe> "

# 用 iframe 标签包裹格式化后的 HTML 代码
html_wrapped = iframe_start + html_formatted + iframe_end

# 显示
display(HTML(html_wrapped))
```

## 其他方法及其缺陷 {#其他方法及其缺陷}
其他方法都需要在调用 `Network()` 时指定 `notebook` 和 `cdn_resources` 参数：

```python
gp = Network(
    notebook=True,
    cdn_resources="in_line",
    height="600px",
    width="100%",
)
gp.from_nx(gx)
```

而每种显示方法都会在某个场景下失效：

1. `display(HTML(gp.generate_html()))` 能在 Colab 中显示关系图且不生成外部文件，但导出的 HTML 中关系图会丢失。
2. `gp.show("net.html")` 能在 Jupyter 中显示，但在 Colab 中无效。
3. `generate_html()`、`save_graph()`，以及 `gp.show("net.html")` 配合 `display(HTML(...))`，都能在 Colab 中正常显示，但会依赖单独的 `net.html` 文件或存放依赖的 `libs/` 文件夹。

## 在线演示 {#在线演示}

<details class="fold"><summary>代码</summary>

```python
# 导入库
import networkx as nx
from pyvis.network import Network
from IPython.display import HTML, display

# 创建一个空的网络关系
gx = nx.MultiDiGraph()

# 添加节点和边
gx.add_edge('a','b')
gx.add_edge('b','d')
gx.add_edge('c','e')
gx.add_edge('e','a')
gx.add_edge('c','d')

# 创建一个空的网络关系图
gp = Network()  # 不指定任何参数

# 将网络关系添加到关系图中
gp.from_nx(gx)

# 获取关系图的完整 HTML 代码
html = gp.generate_html()

# 格式化：仅使用双引号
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

# 用 iframe 标签包裹格式化后的 HTML 代码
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
            <script src="lib/bindings/utils.js"></script>
            <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/dist/vis-network.min.css" integrity="sha512-WgxfT5LWjfszlPHXRmBWHkV2eceiWTOBvrKCNbdgDYTHrT2AeLCGbF4sZlZw3UMN3WtL0tGUoIAKsu8mllg/XA==" crossorigin="anonymous" referrerpolicy="no-referrer" />
            <script src="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/vis-network.min.js" integrity="sha512-LnvoEWDFrqGHlHmDD2101OrLcbsfkrzoSpvtSQtxK3RMnRV0eOkhhBN2dXHKRrUU8p2DGRTk35n4O8nWSVe1mQ==" crossorigin="anonymous" referrerpolicy="no-referrer"></script>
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
        <style type="text/css">
             html, body { margin: 0; height: 100%; overflow: hidden; } .card { border: 0; } #mynetwork { padding: 0; }
             #mynetwork {
                 width: 100%;
                 height: 100vh;
                 background-color: #ffffff;
                 border: 0;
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
                  nodes = new vis.DataSet([{"color": "#97c2fc", "id": "a", "label": "a", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "b", "label": "b", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "d", "label": "d", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "c", "label": "c", "shape": "dot", "size": 10}, {"color": "#97c2fc", "id": "e", "label": "e", "shape": "dot", "size": 10}]);
                  edges = new vis.DataSet([{"from": "a", "to": "b", "width": 1}, {"from": "b", "to": "d", "width": 1}, {"from": "c", "to": "e", "width": 1}, {"from": "c", "to": "d", "width": 1}, {"from": "e", "to": "a", "width": 1}]);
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
        <script>function refit(){network.fit()} addEventListener("load",refit); addEventListener("resize",refit);</script>
    </body>
</html> '></iframe> </div>
