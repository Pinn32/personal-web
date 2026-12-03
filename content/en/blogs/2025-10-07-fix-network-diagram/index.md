---
title: Network Diagram Display in Google Colab
date: '2025-10-07'
description: Display a Pyvis network diagram both in Colab and the exported notebook
  HTML, without dependencies.
tags:
- Python
- Visualization
- Tips
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260712235818208.webp
aliases:
- /blogs/fix-network-diagram/
---

## Problem {#problem}
A pyvis network diagram should display both inside Google Colab and in the HTML file exported from the notebook, without relying on a separate `net.html` file or other dependencies. None of the usual display methods handles all of these cases at once.

## Solution {#solution}
Call `Network()` without parameters, generate the diagram's HTML manually, and wrap it in an iframe through the `srcdoc` attribute. Since the `srcdoc` value is delimited by single quotes, replace all single quotes in the generated HTML with double quotes first.

This method works everywhere the notebook renders: Jupyter, Colab [^1], the exported HTML [^2], and even VS Code.

[^1]: **IPYNB file:** View the [demo file in Colab](https://drive.google.com/file/d/15vy8hmaq_3KK-T9p-TdeNfxfmwPP9V30/view?usp=sharing) or <a href="files/network-test.ipynb" download>download it</a>

[^2]: **HTML file:** View the [demo file in the browser](/pages/en/blogs/2025-10-07-fix-network-diagram/files/network-test.html) or <a href="/pages/en/blogs/2025-10-07-fix-network-diagram/files/network-test.html" download>download it</a>

```python
# create an empty network diagram
gp = Network()  # don't specify parameters
# add network relation to the diagram
gp.from_nx(gx)

# store whole html code of the network diagram
html = gp.generate_html()
# format: only use double quotes
html_formatted = html.replace("'", '"')

# defining iframe tag
iframe_start = """
<iframe
style='display:block; margin:0px; width:100%; height:600px'
frameborder='0'
srcdoc='
"""
iframe_end = " '></iframe> "

# wrap formatted html code with iframe tag
html_wrapped = iframe_start + html_formatted + iframe_end

# display
display(HTML(html_wrapped))
```

## Other Methods and Their Drawbacks {#other-methods-and-their-drawbacks}
The alternatives require specifying `notebook` and `cdn_resources` when calling `Network()`:

```python
gp = Network(
    notebook=True,
    cdn_resources="in_line",
    height="600px",
    width="100%",
)
gp.from_nx(gx)
```

Each display method then fails somewhere:

1. `display(HTML(gp.generate_html()))` renders the diagram in Colab without creating external network files, but the diagram is missing from the exported HTML.
2. `gp.show("net.html")` renders the diagram in Jupyter but not in Colab.
3. All `generate_html()`, `save_graph()`, and `gp.show("net.html")` followed by `display(HTML(...))` renders correctly in Colab, but depends on the separate `net.html` file or `libs/` folder of dependencies.

## Live Demo {#live-demo}

<details class="fold"><summary>Code</summary>

```python
# import libraries
import networkx as nx
from pyvis.network import Network
from IPython.display import HTML, display

# create an empty network relation
gx = nx.MultiDiGraph()

# add nodes and edges
gx.add_edge('a','b')
gx.add_edge('b','d')
gx.add_edge('c','e')
gx.add_edge('e','a')
gx.add_edge('c','d')

# create an empty network diagram
gp = Network()  # don't specify parameters

# add network relation to the diagram
gp.from_nx(gx)

# store whole html code of the network diagram
html = gp.generate_html()

# format: only use double quotes
html_formatted = html.replace("'",'"')

# defining iframe tag
iframe_start = """
<iframe 
sandbox='allow-scripts allow-forms' 
style='display:block; margin:0px; width:100%; aspect-ratio:3/2;' 
frameborder='0' 
srcdoc='
"""
iframe_end = " '></iframe> "

# wrap formatted html code with iframe tag
html_wrapped = iframe_start + html_formatted + iframe_end

# display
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
