---
title: Sankey Diagrams and Network Graphs
date: '2024-12-05'
description: Use Plotly, Pyvis & NetworkX to create sankey & network diagrams.
tags:
- Python
- Plotly
- Sankey Diagram
- Network Diagram
aliases:
- /tutorials/sankey-and-network/
libs:
- plotly-py
---

<details class="fold"><summary>Environment and Versions</summary>

```python
python==3.12
pandas==2.2.2
plotly==5.24.1
matplotlib==3.9.x
pyvis==0.3.2
networkx==3.3
```

</details>

## Sankey Diagrams {#sankey-diagrams}

### What is a Sankey Diagram {#what-is-a-sankey-diagram}

A **Sankey diagram** is a specific type of flow chart where branch widths are proportional to the flow quantity, used to visualize the transfer of energy, money, or materials. It is named after Matthew Henry Phineas Riall Sankey's 1898 diagram of steam engine energy efficiency [(Wikipedia)](https://en.wikipedia.org/wiki/Sankey_diagram).

A Sankey diagram consists of **nodes** and **links**. Nodes represent stages or entities in a process; links represent the flow of resources between nodes, typically directed from a **source node** to a **target node**. The **width** of a link represents the flow quantity, and colors can distinguish different stages or categories. Flow is conserved: the sum of branch widths at each stage is equal.

**Example 1:** The figure below ([Figure 1](#fig-electricity-usage)) shows the flow of electricity in a home: total power on the far left, rooms in the middle, and appliances on the right; link width represents flow quantity, and colors distinguish appliance types.

<figure id="fig-electricity-usage"><img src="files/fig2-electricity-usage.png" alt="Home electricity flow Sankey diagram" loading="lazy"><figcaption>Figure 1: Home electricity flow Sankey diagram</figcaption></figure>

[(Image source: PPCexpo, Example #2)](https://ppcexpo.com/blog/energy-flow-diagram)

**Example 2:** The figure below ([Figure 2](#fig-store-orders)) shows the classification of orders on a shopping website: starting from total orders, broken down by product category, subcategory, and brand; link width represents order quantity, and colors distinguish product categories.

<figure id="fig-store-orders"><img src="files/fig3-store-orders.png" alt="Shopping website order classification Sankey diagram" loading="lazy"><figcaption>Figure 2: Shopping website order classification Sankey diagram</figcaption></figure>

[(Image source: ChartExpo, Example #5)](https://chartexpo.com/blog/sankey-diagram-in-excel#)

### Plotly Graph Object {#plotly-graph-object}

We previously used `plotly.express` — Plotly's high-level interface for creating common charts with simple functions. Drawing Sankey diagrams requires the lower-level interface `plotly.graph_objects`.

> **Low-Level Interface**: Provides basic functions that directly manipulate underlying data, requiring more code to write.\
> **High-Level Interface**: Provides highly integrated functions that are convenient to use but less flexible.\
> For example, `matplotlib.pyplot` is Matplotlib's high-level interface (`plt.hist()`), while importing the lower-level `matplotlib` module gives access to functions like `mpl.axes.Axes()`.

```python
# Import plotly via low-level interface, aliased as go
import plotly.graph_objects as go
```

### Functions and Classes {#functions-and-classes}

We will use `go.Sankey()` to store Sankey diagram data, then use `go.Figure()` to render it. Strictly speaking, `go.Sankey()` is a **constructor** of a **class**, and calling it creates an object that stores the Sankey diagram data; the same applies to `go.Figure()`.

Common Python terminology relationships are shown in [Table 1](#tbl-terminology):

<p class="tblcap" id="tbl-terminology">Table 1: Python terminology relationships (note: <code>pd</code>, <code>go</code> are library interfaces; <code>df</code> is a concrete object)</p>

| Concept | Related Concept | Example |
|:------:|:---------:|:------|
| Function | Parameter | <code>pd.read_csv(<wbr>encoding='utf-8')</code> |
| Object | Method | `df.sample(size=10)` |
| Class | Property | `go.Sankey(node=..., link=...)` |
| Object | Attribute | `df.columns` |

### Dictionaries {#dictionaries}

A **dictionary (dict)** is a Python data structure that stores data as **key-value pairs**. There are three common ways to create one:

```python
# Method 1
d1 = {'a': 1, 'b': 2, 'c': 3}  # keys must be quoted

# Method 2
d2 = dict(a=1, b=2, c=3)  # no quotes needed

# Method 3
keys = ['a', 'b', 'c']  # define keys and values separately
values = [1, 2, 3]
d3 = dict(zip(keys, values))  # zip() pairs them together, dict() converts to a dictionary

print(d1)
print(d2)
print(d3)
```

````out
{'a': 1, 'b': 2, 'c': 3}
{'a': 1, 'b': 2, 'c': 3}
{'a': 1, 'b': 2, 'c': 3}
````

**Key differences between lists and dictionaries:**

- Lists are ordered, elements can repeat, and elements are accessed by position (index, starting from 0).
- Dictionaries are unordered, keys must be unique (values can repeat), and values are accessed by key.

```python
# Example: animals and their sounds
animal_with_sound = {'cat': 'meow', 'dog': 'woof', 'duck': 'quack'}
sound = ['meow', 'woof', 'quack']
```

```python
# List: access elements by position (index)
sound[0]
```

````out
'meow'
````

```python
# Dict: access values by key (note: dicts are unordered, cannot use index)
animal_with_sound['cat']
```

````out
'meow'
````

### Drawing Sankey Diagrams {#drawing-sankey-diagrams}

References:

> [Plotly Official Sankey Diagram Tutorial](https://plotly.com/python/sankey-diagram/)\
> [plotly.graph_objects.Sankey() Documentation](https://plotly.com/python-api-reference/generated/plotly.graph_objects.Sankey.html)

#### Building the Sankey Object {#building-the-sankey-object}

**Step 1:** Use `go.Sankey()` to create the Sankey diagram object. In the node names, A/B/C represent three stages, and numbers represent different nodes within the same stage.

```python
# Parameter configuration for go.Sankey()

sankey_data = go.Sankey(   # define the sankey_data variable

    ##########################################################################
    # Node
    node = dict(

        # Node labels
        label = ['A1','A2','B1','B2','C1','C2'],

        # Node colors: one-to-one correspondence with node labels
        color = [
            'yellow', 'yellow', 'tomato', 'tomato',
            'cornflowerblue', 'cornflowerblue',
        ],

        # Node spacing (padding) and thickness (unit: px)
        pad = 30,
        thickness = 20,

        # Node border
        line = dict(
            color = 'black', # border color
            width = 5,       # border width (unit: px)
        )
    ),

    ##########################################################################
    # Link
    link = dict(

        # Source nodes: index in the node label list
        source = [0, 1, 0, 2, 3, 3],

        # Target nodes: index in the node label list
        target = [2, 3, 3, 4, 4, 5],

        # Link flow values: corresponding to source and target lists
        value = [8, 4, 2, 8, 4, 2],

        # Link colors: corresponding to the above
        color = [
            'sandybrown', 'sandybrown', 'sandybrown',
            'thistle', 'thistle', 'thistle',
        ],

        # Link arrow length: pointing from source to target (default 0, no arrow)
        arrowlen = 15
    )
)

##############################################################################
# Check the data type of sankey_data
print('Data type:\n', type(sankey_data),'\n')

# Check the content of sankey_data
print('Content:\n', sankey_data)
```

````out
Data type:
 <class 'plotly.graph_objs._sankey.Sankey'> 

Content:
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

As seen from the output, `sankey_data` is a Plotly Sankey object, with parameters stored in nested dictionaries.

When building a Sankey object, note that values in the source and target node lists are **indices** into the node label list, not node names themselves. For example, `0` in `source = [0, 1, 0, 2, 3, 3]` refers to the first node 'A1', `1` refers to the second node 'A2', and so on. Therefore, you must ensure that indices match the order of nodes in the label list, otherwise links will point to the wrong nodes.

#### Rendering the Figure {#rendering-the-figure}

**Step 2:** Use `go.Figure()` to render the figure:

```python
# Render figure
fig = go.Figure(sankey_data)

# Update layout
fig.update_layout(
    height=400,
    title_text='Sample Sankey Diagram',
    title_x=0.5, title_y=0.95, # title position
    margin=dict(
        l=60, r=60, t=60, b=20,
    ),
    font={'style': 'italic'},
)

# Display figure
# fig.show(renderer='notebook')  # if use VS Code or Jupyter, use this line
fig.show()
```

<figure id="fig-sankey-sample"><div>

<div class="outhtml"><div>                            <div id="81732d0d-def8-437d-bb3c-06cfcee3b56a" class="plotly-graph-div" style="height:400px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("81732d0d-def8-437d-bb3c-06cfcee3b56a")) {                    Plotly.newPlot(                        "81732d0d-def8-437d-bb3c-06cfcee3b56a",                        [{"link":{"arrowlen":15,"color":["sandybrown","sandybrown","sandybrown","thistle","thistle","thistle"],"source":[0,1,0,2,3,3],"target":[2,3,3,4,4,5],"value":[8,4,2,8,4,2]},"node":{"color":["yellow","yellow","tomato","tomato","cornflowerblue","cornflowerblue"],"label":["A1","A2","B1","B2","C1","C2"],"line":{"color":"black","width":5},"pad":30,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"title":{"text":"Sample Sankey Diagram","x":0.5,"y":0.95},"margin":{"l":60,"r":60,"t":60,"b":20},"font":{"style":"italic"},"height":400},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('81732d0d-def8-437d-bb3c-06cfcee3b56a');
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
<figcaption>Figure 3: Sample Sankey Diagram</figcaption></figure>

As shown in [Figure 3](#fig-sankey-sample), A/B/C represent three stages, and numbers represent different nodes within the same stage. Link width represents flow quantity, and colors distinguish different stages or categories.

#### Pre-defining Variables {#pre-defining-variables}

As the number of nodes grows, managing indices becomes difficult. To address this, we can define a dictionary to **look up the index of a node by its name**, making the data construction more intuitive:

```python
# Define a list variable to store node names
node_names = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

# Generate index list corresponding to nodes using range(len())
node_ids = range(len(node_names))

# Build a name-to-index dictionary
nodes = dict(zip(node_names, node_ids))
```

```python
nodes['B2']  # look up the index for a node by name
```

````out
3
````

This allows you to look up the index of **source nodes** and **target nodes** in the **node label list** by name.

At the same time, for long parameters, you can **pre-define variables and pass them into the function**, making the code cleaner and easier to maintain. The following code redraws the same Sankey diagram shown in [Figure 3](#fig-sankey-sample) above:

```python
##############################################################################
# Values needed for node parameters

# Define node colors
node_colors = [
    'yellow', 'yellow', 'tomato', 'tomato',
    'cornflowerblue', 'cornflowerblue',
]

# Define the complete node parameter
node_definition = dict(
    pad=15,
    thickness=20,
    line=dict(color='black', width=5),
    label=node_names,   # use the node name variable defined above
    color=node_colors,  # use the node color variable just defined
)

##############################################################################
# Values needed for link parameters

# Look up indices by node name to define sources and targets
sources = [
    nodes['A1'], nodes['A1'], nodes['A2'],
    nodes['B1'], nodes['B2'], nodes['B2'],
]
targets = [
    nodes['B1'], nodes['B2'], nodes['B2'],
    nodes['C1'], nodes['C1'], nodes['C2'],
]

# Define link flow values and colors
values = [8, 4, 2, 8, 4, 2]
link_colors = [
    'sandybrown', 'sandybrown', 'sandybrown',
    'thistle', 'thistle', 'thistle',
]

# Define the complete link parameter
link_definition = dict(
    source=sources,
    target=targets,
    value=values,
    color=link_colors,
    arrowlen=15,
)

##############################################################################
# Draw the Sankey diagram

# Pass the pre-defined node_definition and link_definition into the function
fig = go.Figure(
    go.Sankey(
        node = node_definition,
        link = link_definition,
    )
)

# Update layout
fig.update_layout(
    height=400,
    title_text='Sample Sankey Diagram - Redrawn',
    title_x=0.5, title_y=0.95,
    margin=dict(
        l=60, r=60, t=60, b=20,
    ),
    font={'style': 'italic'},
)
fig.show() # display the chart
```

<figure id="fig-sankey-sample-new"><div>

<div class="outhtml"><div>                            <div id="533a6385-b99e-4848-93d8-7cccdc8b297b" class="plotly-graph-div" style="height:400px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("533a6385-b99e-4848-93d8-7cccdc8b297b")) {                    Plotly.newPlot(                        "533a6385-b99e-4848-93d8-7cccdc8b297b",                        [{"link":{"arrowlen":15,"color":["sandybrown","sandybrown","sandybrown","thistle","thistle","thistle"],"source":[0,0,1,2,3,3],"target":[2,3,3,4,4,5],"value":[8,4,2,8,4,2]},"node":{"color":["yellow","yellow","tomato","tomato","cornflowerblue","cornflowerblue"],"label":["A1","A2","B1","B2","C1","C2"],"line":{"color":"black","width":5},"pad":15,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"title":{"text":"Sample Sankey Diagram - Redrawn","x":0.5,"y":0.95},"margin":{"l":60,"r":60,"t":60,"b":20},"font":{"style":"italic"},"height":400},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('533a6385-b99e-4848-93d8-7cccdc8b297b');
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
<figcaption>Figure 4: Sample Sankey Diagram - Redrawn</figcaption></figure>

The redrawn result is identical to the original. But by pre-defining data as variables, you only need to adjust variable values when modifying data, making the code cleaner and easier to maintain.

#### Modifying Color Transparency {#modifying-color-transparency}

To **modify link color transparency**, use RGBA values instead of color name strings. The RGBA format is `(red, green, blue, alpha)`, where `alpha` represents opacity (0 = fully transparent, 1 = fully opaque). Both `"sandybrown"` and `"thistle"` are CSS preset color names, which can be found at [w3schools CSS Colors](https://www.w3schools.com/cssref/css_colors.php) or the [Matplotlib Color Reference](https://matplotlib.org/stable/gallery/color/named_colors.html).

```python
# Import library for handling RGBA values
import matplotlib.colors as c
```

```python
# Use c.to_rgba() to find RGB values and set alpha
c.to_rgba('sandybrown', 0.5)
```

````out
(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)
````

Plotly supports specifying RGBA colors using the string format `'rgba(r, g, b, a)'`.

```python
# Define strings to store RGBA values for transparent colors
faint_sandybrown = 'rgba' + str(c.to_rgba('sandybrown', 0.5)) # + concatenates strings
faint_thistle = 'rgba' + str(c.to_rgba('thistle', 0.5))

# Print the strings
print(faint_sandybrown)
print(faint_thistle)
```

````out
rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)
rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)
````

```python
# Redefine link colors
link_colors = [
    faint_sandybrown, faint_sandybrown, faint_sandybrown,
    faint_thistle, faint_thistle, faint_thistle,
]

# Update chart
fig.update_traces(link_color=link_colors)

fig.update_layout(
    height=400,
    title_text='Sample Sankey Diagram - 50% Link Transparency',
    title_x=0.5, title_y=0.95,
    margin=dict(
        l=60, r=60, t=60, b=20,
    ),
    font={'style': 'italic'},
)
fig.show()
```

<figure id="fig-sankey-sample-faint"><div>

<div class="outhtml"><div>                            <div id="9a7c4efa-3a10-47f5-a34b-7fc222f9db74" class="plotly-graph-div" style="height:400px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("9a7c4efa-3a10-47f5-a34b-7fc222f9db74")) {                    Plotly.newPlot(                        "9a7c4efa-3a10-47f5-a34b-7fc222f9db74",                        [{"link":{"arrowlen":15,"color":["rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)","rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)","rgba(0.9568627450980393, 0.6431372549019608, 0.3764705882352941, 0.5)","rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)","rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)","rgba(0.8470588235294118, 0.7490196078431373, 0.8470588235294118, 0.5)"],"source":[0,0,1,2,3,3],"target":[2,3,3,4,4,5],"value":[8,4,2,8,4,2]},"node":{"color":["yellow","yellow","tomato","tomato","cornflowerblue","cornflowerblue"],"label":["A1","A2","B1","B2","C1","C2"],"line":{"color":"black","width":5},"pad":15,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"title":{"text":"Sample Sankey Diagram - 50% Link Transparency","x":0.5,"y":0.95},"margin":{"l":60,"r":60,"t":60,"b":20},"font":{"style":"italic"},"height":400},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('9a7c4efa-3a10-47f5-a34b-7fc222f9db74');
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
<figcaption>Figure 5: Sample Sankey Diagram - 50% Link Transparency</figcaption></figure>

## Network Graphs {#network-graphs}

### Comparing Sankey Diagrams and Network Graphs {#comparing-sankey-diagrams-and-network-graphs}

Both Sankey diagrams and network graphs visualize relational data, but with different emphases, as shown in [Table 2](#tbl-sankey-vs-network):

<p class="tblcap" id="tbl-sankey-vs-network">Table 2: Comparison of Sankey Diagrams and Network Graphs</p>

| Feature | Sankey Diagram | Network Graph |
|:-------:|:---------------:|:-------------:|
| Primary Use | Visualize resource flow quantities | Visualize connections between nodes |
| Node Meaning | Process stage or entity | Individual (e.g., a user) |
| Connection Name | Link | Edge |
| Connection Direction | Directed (source → target) | Can be directed or undirected |
| Connection Width | Represents flow quantity | No width distinction |
| Key Characteristics | Hierarchical, flow conservation | Connection strength and relational distance |
| Application Examples | Energy distribution, cost allocation | Social networks, computer networks |

### Drawing Network Graphs {#drawing-network-graphs}

Install `pyvis` before use (includes networkx).

```python
pip install pyvis
```

In a local environment (Jupyter), installation persists and can be reused; in Google Colab's virtual environment, installation only applies to the current file and must be repeated for new files.

```python
# Import libraries for drawing network graphs
from pyvis.network import Network
import networkx as nx
```

**Step 1: Create network relationships with networkx**

```python
# Create an empty undirected graph
gx = nx.Graph()
# Note: use nx.MultiDiGraph() to create a directed graph instead
```

```python
# Add nodes and edges to the empty graph gx
gx.add_edge('a', 'b')  # edge from 'a' to 'b'
gx.add_edge('b', 'd')
gx.add_edge('c', 'e')
gx.add_edge('e', 'a')
gx.add_edge('c', 'd')
```

**Step 2: Output an interactive network graph with pyvis**

```python
# Create an empty interactive network graph object
gp = Network()

# Load network relationships from gx
gp.from_nx(gx)

# Output as a standalone HTML file
gp.show('net.html', notebook=False)
# notebook=False let the fig not be rendered in Jupyter output cell
# only use True when you are using Jupyter & browser
```

The output standalone HTML file is saved in the current directory ([view source code and files](https://github.com/Pinn32/pinn32.github.io/tree/main/zh/tutorials/sankey-and-network)). In Colab, it can be found in the left file panel, as shown in [Figure 6](#fig-colab). Download it and open it in a browser to see the result shown in [Figure 7](#fig-network-sample).

<figure id="fig-colab"><img src="files/fig6-colab.png" alt="The output HTML file is automatically saved in Colab&#x27;s file panel" loading="lazy"><figcaption>Figure 6: The output HTML file is automatically saved in Colab's file panel</figcaption></figure>

<figure id="fig-network-sample" style="max-width:60%"><img src="files/fig7-network-sample.gif" alt="Network graph HTML output demonstration (animated GIF)" loading="lazy"><figcaption>Figure 7: Network graph HTML output demonstration (animated GIF)</figcaption></figure>

```python
print(gp.nodes[0])    # view info for the first node (index 0)
```

````out
{'color': '#97c2fc', 'size': 10, 'id': 'a', 'label': 'a', 'shape': 'dot'}
````

**Manually modifying node attributes:**

```python
# Modify node attributes
gp.nodes[0]['color'] = 'red' # color
gp.nodes[0]['size'] = 20     # size

# Rename the output file to avoid overwriting the original
gp.show('net-modified.html', notebook=False)
```

The modified result is shown in [Figure 8](#fig-network-sample-modified):

<figure id="fig-network-sample-modified" style="max-width:50%"><img src="files/fig8-network-sample-modified.png" alt="Modified network graph" loading="lazy"><figcaption>Figure 8: Modified network graph</figcaption></figure>

### Displaying Network in Output Cells {#displaying-network-in-output-cells}

There are a few approaches to render interactive network diagrams in output cells (see [this blog](/en/blogs/2025-10-07-fix-network-diagram/)). Below shows the approach with the most adaptability that can render networks in any environment without external files or dependencies.

<details class="fold"><summary>Code</summary>

```python
from IPython.display import HTML, display

# store network's html code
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
            <script src="/pages/en/tutorials/2024-12-05-sankey-and-network/lib/bindings/utils.js"></script>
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

### Reading Network Relationships from a File {#reading-network-relationships-from-a-file}

In addition to manual creation, network relationship data can also be read from a CSV file. The following example uses ***beer and curry*** tweet data [(view source file)](https://github.com/Pinn32/pinn32.github.io/blob/main/src/data/beer-and-curry.csv): original posters mentioned other users, forming directed edges from the original poster (source node) to the mentioned user (target node).

```python
###############################################################################
# Data preprocessing

# Import pandas to handle the CSV file
import pandas as pd

# Read the CSV file
path = '../../../src/data/beer-and-curry.csv'
df = pd.read_csv(path)

# Drop rows with no mentions
df.dropna(subset='mentions', inplace=True)

###############################################################################
# Create network relationships

# Create an empty directed graph
gx1 = nx.MultiDiGraph()

# Loop over all rows
for i in df.index:
    user = df.loc[i, 'user']              # get the user as source node
    mentions = df.loc[i, 'mentions']      # get all mentions in a post
    mentions = mentions.replace(' ', '')  # remove spaces
    mentions = mentions.split('@')        # split by '@' to get individual mentions
    mentions.pop(0)                       # first element after split is empty, remove it

    for mention in mentions:
        gx1.add_edge(user, mention)       # add all nodes and edges

###############################################################################
# Draw the network graph

gp1 = Network()   # create an empty network graph
gp1.from_nx(gx1)  # load network relationships
gp1.show('net-from-csv.html', notebook=False)  # output HTML file
```

The output network graph is complex; rendering may take 1–2 minutes — do not close the browser during this time. The overall view is shown in [Figure 9](#fig-network-overview), and a detail view in [Figure 10](#fig-network-detail).

<figure id="fig-network-overview"><img src="files/fig9-network-overview.png" alt="Social network graph: overall view" loading="lazy"><figcaption>Figure 9: Social network graph: overall view</figcaption></figure>

<figure id="fig-network-detail"><img src="files/fig10-network-detail.png" alt="Social network graph: detail view" loading="lazy"><figcaption>Figure 10: Social network graph: detail view</figcaption></figure>

Network graphs can be used to study social networks, identify strong/weak connections and high-influence users, and analyze potential information cocoon or echo chamber phenomena.
