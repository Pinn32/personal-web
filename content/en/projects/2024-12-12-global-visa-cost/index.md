---
title: Global Visa Cost Geographical Analysis
date: '2024-12-12'
description: A comparative study of visa costs across countries, exploring affordability
  and geographic patterns.
tags:
- Python
- Sankey Diagram
- Choropleth Map
aliases:
- /projects/global-visa-cost/
libs:
- plotly-py
---

<details class="fold"><summary>Environment &amp; Versions</summary>

```python
python==3.12
pandas==2.2.2
matplotlib==3.9.x
plotly==5.24.1
```

</details>

## Introduction {#introduction}

This project uses the Global Visa Cost Dataset (Recchi et al., 2020) created by researchers from the European University Institute's Migration Policy Centre, which provides detailed information on visa costs between country pairs for seven categories in 2019 (see [Appendix](#appendix) for further explanation). Data was primarily collected manually from governmental websites. Three types of interactive graphs – Sankey diagram, bar chart, and choropleth – will be employed to visualize data in the following sections.

<details class="fold"><summary>Code</summary>

```python
import pandas as pd  # to deal with DataFrames

# Defining path to the dataset file and reading in the dataset
path = "../../../src/data/GMP_GlobalVisaCostDataset_version1.1.csv"
df = pd.read_csv(path, delimiter='\t') # read in tab separated CSV file

#【delimiter】
# This parameter determines the separator used to interpret the in CSV file, 
# where '\t' denotes a tab character (Pandas, 2024e).
```

</details>

## Data Visualization and Analysis {#data-visualization-and-analysis}

### Sankey Diagram {#sankey-diagram}

#### Cleaning DataFrame {#cleaning-dataframe}

<details class="fold"><summary>Code</summary>

```python
## Defining a new variable df0 to store DataFrame without missing data 
# in the specified columns, to ensure that the sankey diagram will 
# only contain valid nodes.

df0 = df.dropna(
    subset=[
        'tourist_visa',
        'source',
        'source_region',
        'source_subregion',
    ]
)

#【.dropna()】
# This method drops rows with any missing values (Pandas, 2024b).

#【subset】
# This parameter specifies which columns to consider when removing rows with 
# missing values. In this case, these are the columns to be used for 
# creating sankey diagram.

# For convenience, this project will only use data about tourist visa, 
# as the most common type of visa (Recchi et al., 2021, p. 7).
```

</details>

#### Defining Nodes {#defining-nodes}

<details class="fold"><summary>Code</summary>

```python
##############################################################################
## Defining lists to store labels for nodes
source_region_labels = list(df0['source_region'].unique())
source_subregion_labels = list(df0['source_subregion'].unique())

#【.unique()】
# This method returns an Array object containing a list of unique values 
# from a Series object (Pandas, 2024f). In this case, the columns 
# 'source_region' and 'source_subregion' in the DataFrame df0 serve as 
# the Series objects, where missing values are already dropped via 
# .dropna() method. Subsequently, .unique() method is used to return 
# Array objects containing lists of unique values from each column. 
# These values will be used to create node labels. 

#【list()】
# This built-in Python function (also class) converts the input to 
# a list (Python, 2024a). In this case, it is used to convert the 
# Array objects mentioned above into Python list objects.

##############################################################################
## Combining lists to define an entire list storing all node labels
node_labels = ['World'] + source_region_labels + source_subregion_labels

#【+】
# This operator concatenates two or more sequences (e.g., lists) 
# into a single sequence (Python, 2024b). In this case, it is used 
# to combine lists of node labels into a single list.

#【'World'】
# 'World' is added to the start of the list, serving as the root node label.

##############################################################################
## Defining an an iterable range object to store the index for each node
node_ids = range(len(node_labels))

#【len()】
# This built-in Python function returns the number of items in an object 
# (i.e., the length of an object), which can be a sequence (e.g., list) 
# or a collection (e.g., dictionary) (Python, 2024a). In this case, 
# it is used to return the length of the list node_labels storing 
# all node labels, which equals to 23.

#【range()】
# This built-in Python function (also class) returns a sequence of numbers, 
# starting from zero by default (Python, 2024a). In this case, 
# range(23) starts from 0 to 22, which equal to the indices of items 
# in the list node_labels.

##############################################################################
## Defining a dictionary to store the label and index for each node
nodes = dict(zip(node_labels, node_ids))

#【zip()】
# This built-in Python function iterate over several iterables in parallel, 
# producing tuples with an item from each one (Python, 2024a).

#【dict()】
# This built-in Python function (also class) creates a dictionary from 
# two or more sequences (Python, 2024a). In this case, it is used 
# to create a dictionary where the keys are node labels 
# and values are the indices of node labels.
```

</details>

#### Defining Links {#defining-links}

<details class="fold"><summary>Code</summary>

```python
##############################################################################
## Creating an aggregated DataFrame to store relevant data, which will be used 
# to calculate the value of link towards each subregion.
to_subregion_value = df0.groupby('source_subregion').agg(
    {
    'source_region':'first', # the region of each subregion 
    'tourist_visa':'mean', # mean of tourist visa cost in each subregion
    }
)

#【.groupby()】
# This method is used to group rows of df0 based on the column 'source_region'.

#【.agg()】
# This method is used to calculate the aggregation of values in each group.

#【'first'】
# This aggregation function returns the first entry of each column within 
# each group in the DataFrameGroupBy object (Pandas, 2024a). 
# In this case, it is used to select the first region encountered 
# in each group of subregions (i.e., the region for each subregion).

##############################################################################
## Creating an aggregated DataFrame to store values of link towards each region.
to_region_value = (
    to_subregion_value
    .groupby('source_region')
    .agg({'tourist_visa':'sum'})
)

##############################################################################
## Creating empty lists to store the source, source, and value for each link
sources = [] # to be filled with the indices of node labels of source nodes
targets = [] # to be filled with the indices of node labels of target nodes
values = [] # to be filled with the values for each link (tourist_visa)

## From 'World' to regions
for region in source_region_labels:

    # Append 'World' as the source nodes
    sources.append(nodes['World'])

    # Append each region as the target nodes
    targets.append(nodes[region])

    # Append values in df0_agg1 for each region as the value for each link
    values.append(to_region_value.loc[region,'tourist_visa'])

## From regions to subregions
for subregion in source_subregion_labels:

    # Append each corresponding region as the source nodes
    # get the corresponding region
    region = to_subregion_value.loc[subregion,'source_region']
    sources.append(nodes[region])

    # Append each subregion as the target nodes
    targets.append(nodes[subregion]) 
    
    # Append values in df0_agg2 for each subregion as the value for each link
    values.append(to_subregion_value.loc[subregion,'tourist_visa'])
```

</details>

#### Assigning Colors {#assigning-colors}

<details class="fold"><summary>Code</summary>

```python
print("Source Regions:")
print(source_region_labels) # Checking regions in df0
```

</details>

````out
Source Regions:
['Asia', 'Africa', 'Europe', 'Americas', 'Oceania']
````

<details class="fold"><summary>Code</summary>

```python
##############################################################################
## Defining a dictionary to store region colors

region_colors = {
    'Africa': '#6B3A09',  # Brown
    'Asia': '#7FA709',  # Green
    'Americas': '#EC6C92', # Pink
    'Oceania': '#F5DA29',  # Yellow
    'Europe': '#85D6D5',  # Blue
}

# These colors are generated (in hex) via Nichols's (no date) 
# color palette generator for better visibility to color blind people.

##############################################################################
## Defining node colors based on regions

node_colors = []  # Creating an empty list to store node colors

# Using for loop to append node colors to the list
for label in node_labels:
    if label in source_region_labels:
        node_colors.append(region_colors[label])
    
    elif label in source_subregion_labels:
        # get the corresponding region
        region = to_subregion_value.loc[label,'source_region']
        node_colors.append(region_colors[region])

    else: # if label is 'World'  
        node_colors.append('silver') 

##############################################################################
## Define link colors with transparency
import matplotlib.colors as c  # to create faint colors in RGBA format

## Defining strings to store faint colors for links in RGBA format
faint_Africa = 'rgba'+str(c.to_rgba(region_colors['Africa'], 0.5)) 
faint_Asia = 'rgba'+str(c.to_rgba(region_colors['Asia'], 0.5)) 
faint_Americas = 'rgba'+str(c.to_rgba(region_colors['Americas'], 0.5)) 
faint_Oceania = 'rgba'+str(c.to_rgba(region_colors['Oceania'], 0.5)) 
faint_Europe = 'rgba'+str(c.to_rgba(region_colors['Europe'], 0.5))

# 0.5: alpha=0.5, means 50% transparency of colors

##############################################################################
## Defining a dictionary to store faint link colors based on regions
faint_region_colors = {
    'Africa': faint_Africa,  # faint brown
    'Asia': faint_Asia,  # faint green
    'Americas': faint_Americas,  # faint pink
    'Oceania': faint_Oceania,  # faint yellow
    'Europe': faint_Europe,  # faint blue
}

##############################################################################
## Defining link colors based on regions
link_colors = []  # Creating an empty list to store link colors

# Using for loop to append link colors to the list
for source, target in zip(sources, targets):
    if node_labels[source] in source_region_labels:
        link_colors.append(faint_region_colors[node_labels[source]])
    
    elif node_labels[target] in source_region_labels:
        link_colors.append(faint_region_colors[node_labels[target]])

##############################################################################
# Check if the number of node colors matches the number of nodes
print('Number of node colors matches nodes?')
print(len(node_colors) == len(nodes))

# Check if the number of link colors matches the number of links
print('Number of link colors matches links?')
print(len(link_colors) == len(sources) == len(targets) == len(values))
```

</details>

````out
Number of node colors matches nodes?
True
Number of link colors matches links?
True
````

#### Creating Sankey Diagram {#creating-sankey-diagram}

<details class="fold"><summary>Code</summary>

```python
##############################################################################
import plotly.graph_objects as go  # to create sankey diagram

## Creating a Sankey object to store sankey data via go.Sankey() function

sankey_data = go.Sankey(   # defining a variable to store sankey data
    # defining nodes
    node = dict(
        label = node_labels,  # labels for nodes
        color = node_colors,  # colors for nodes
        pad = 30,  # the horizontal distance between nodes
        thickness = 20,  # thickness of nodes
        line = {'color':'black','width':0.5},  # style for node outlines
    ),

    # defining links
    link = dict(
        source = sources,  # indices of source nodes in node_labels
        target = targets,  # indices of target nodes in node_labels
        value = values,  # values for links
        color = link_colors, # colors for links
    )
)

##############################################################################
# Creating a Figure object to store sankey data via go.Figure() function
fig1 = go.Figure(sankey_data)

# Updating layout of the figure
fig1.update_layout(
    # width = 800, height = 600,
    margin = dict(t=60, b=24, l=20, r=20),  # margins
    title_text = '''
        Sankey diagram of average tourist visa costs from each area
    ''',
    title_x = 0.5, title_y = 0.95,  # location of the title
    font = {'style':'italic'},      # font style of the figure
) 
    #【.update_layout()】
    # This method is used to update the layout of the figure, 
    # including the size, title, font, etc. (Plotly, 2024b).

# fig1.show(config = {"responsive": True})      # display the sankey diagram
fig1.show()      # display the sankey diagram

    #【renderer】
    # This parameter is used to specify the renderer used to render
    # the figure (Plotly, 2024b), and 'notebook' refers to Jupyter notebook.

    # This project is edited and exported to HTML file using
    # Visual Studio Code with Jupyter extensions, in which case
    # renderer='notebook' is effective for diagram display within
    # Visual Studio Code and the exported HTML file. However,
    # this argument seems not working for diagram display within output
    # cells using Jupyter (but working for exported HTML file).
```

</details>

<figure id="fig-sankey"><div>

<div class="outhtml"><div>                            <div id="6add661e-fbd9-4760-9257-ce8d350854e3" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("6add661e-fbd9-4760-9257-ce8d350854e3")) {                    Plotly.newPlot(                        "6add661e-fbd9-4760-9257-ce8d350854e3",                        [{"link":{"color":["rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.4196078431372549, 0.22745098039215686, 0.03529411764705882, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.9254901960784314, 0.4235294117647059, 0.5725490196078431, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.4196078431372549, 0.22745098039215686, 0.03529411764705882, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.9254901960784314, 0.4235294117647059, 0.5725490196078431, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.9254901960784314, 0.4235294117647059, 0.5725490196078431, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.5215686274509804, 0.8392156862745098, 0.8352941176470589, 0.5)","rgba(0.4196078431372549, 0.22745098039215686, 0.03529411764705882, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)","rgba(0.4980392156862745, 0.6549019607843137, 0.03529411764705882, 0.5)","rgba(0.9607843137254902, 0.8549019607843137, 0.1607843137254902, 0.5)"],"source":[0,0,0,0,0,1,2,3,1,4,5,3,3,4,1,1,3,2,5,5,1,5],"target":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22],"value":[244.68864582547047,109.63453231805599,91.4386698438249,67.4338084090766,129.65787943521013,58.798402622682744,52.096573148697594,25.686382833663792,48.5868679872714,35.82588366744395,24.235721094736842,17.958424176911656,28.707008410359283,31.607924741632655,44.72967524698301,37.42232191786667,19.086854422890173,57.5379591693584,36.29696432100313,33.04363579950187,55.15137805066667,36.0815582199683]},"node":{"color":["silver","#7FA709","#6B3A09","#85D6D5","#EC6C92","#F5DA29","#7FA709","#6B3A09","#85D6D5","#7FA709","#EC6C92","#F5DA29","#85D6D5","#85D6D5","#EC6C92","#7FA709","#7FA709","#85D6D5","#6B3A09","#F5DA29","#F5DA29","#7FA709","#F5DA29"],"label":["World","Asia","Africa","Europe","Americas","Oceania","Southern Asia","Sub-Saharan Africa","Southern Europe","Western Asia","Latin America and the Caribbean","Australia and New Zealand","Western Europe","Eastern Europe","Northern America","South-eastern Asia","Eastern Asia","Northern Europe","Northern Africa","Melanesia","Micronesia","Central Asia","Polynesia"],"line":{"color":"black","width":0.5},"pad":30,"thickness":20},"type":"sankey"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"margin":{"t":60,"b":24,"l":20,"r":20},"title":{"text":"\n        Sankey diagram of average tourist visa costs from each area\n    ","x":0.5,"y":0.95},"font":{"style":"italic"}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('6add661e-fbd9-4760-9257-ce8d350854e3');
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
<figcaption>Figure 1: Sankey diagram of average tourist visa costs from each area</figcaption></figure>

As shown above, [Figure 1](#fig-sankey) illustrates the distribution of average tourist visa costs from global regions (e.g., Asia, Europe, Africa) to their corresponding subregions (e.g., Eastern Asia, Northern Europe). The width of the links from regions to subregions represents the average tourist visa cost per country (as countries of origin) in each subregion, while the widths of the links on the left-hand side (from the ‘World’ node to each region node) are the sum of their corresponding links towards the subregions. Overall, this Sankey diagram ([Figure 1](#fig-sankey)) shows the flow of global tourist visa costs.

<figure id="fig-sankey-sorted"><img src="files/fig2-sankey-sorted.png" alt="Sankey diagram of average tourist visa costs from each area (sorted)" loading="lazy"><figcaption>Figure 2: Sankey diagram of average tourist visa costs from each area (sorted)</figcaption></figure>

Moreover, [Figure 2](#fig-sankey-sorted) provides the same Sankey diagram with manually sorted subregion nodes by their links’ values (average tourist visa costs), which could be of better interpretation for gaps between areas in tourist visa costs. As shown in [Figure 2](#fig-sankey-sorted), subregions belonging to Asia and Africa exhibit significantly larger flows, indicating their higher overall tourist visa cost. In contrast, smaller flows can be seen in Europe, Australia and New Zealand, and Northern America, reflecting their lower average tourist visa costs. Meanwhile, within Asia, the Southern Asia area has the highest figure whereas Eastern Asia has the lowest. Likewise, Western Europe has the lowest figure among all European areas.

In general, [Figure 1](#fig-sankey) and [Figure 2](#fig-sankey-sorted) reveal potential inequality between countries in different areas regarding the ability to leave their country. This gap will be further demonstrated in the following sections on the bar chart ([Figure 3](#fig-bar-visa-cost) and [Figure 4](#fig-bar-daily-income)).

### Bar Chart {#bar-chart}

#### Aggregating Data {#aggregating-data}

<details class="fold"><summary>Code</summary>

```python
import plotly.express as px  # to create plotly interactive graphs

# Aggregating data in order to draw the bar chart
bar_agg = df.groupby('source_subregion').agg(
    {
    'source_region':'first', # region of each subregion
    'tourist_visa':'mean',   # average tourist visa cost
    'tourist_perdailyincome':'mean', # average tourist visa cost per daily income
    }
).reset_index()  # resetting index to make 'source_subregion' a regular column

#【.reset_index()】
# This method is used to reset the index of the aggregated DataFrame, 
# placing all columns into a single level index (Pandas, 2024c). 
# Namely, transform the automatically generated index ('source_subregion') 
# into a regular column.
```

</details>

#### Creating Bar Chart {#creating-bar-chart}

<details class="fold"><summary>Code</summary>

```python
# Creating a bar chart to show average tourist visa cost in each subregion

fig2 = px.bar(
    bar_agg, x = 'tourist_visa', y = 'source_subregion',
    labels = {  # assigning x and y labels 
        'tourist_visa':'Average tourist visa cost ($)',  
        'source_subregion':'Subregion',
    },
    color = 'source_region',  # grouping bars by region in different colors
    color_discrete_map = region_colors  # assigning colors (previously defined)
)

# Updating layout properties of the figure
fig2.update_layout(
    # width=800, height=480,
    margin = dict(t = 90, b = 10),    # margin top & bottom
    title_text='Average tourist visa costs per subregion',
    title_x = 0.5, title_y = 0.95,    # location of the title
    titlefont = {'style': 'italic'},  # font style of the title
    yaxis = {'categoryorder': 'total ascending'}, # sort by values ascending
    legend = {
        'title':'Region',
        'orientation': 'h',  # horizontal oriented legend
        'xanchor': 'right',
        'yanchor': 'bottom', 
        'x': 1, 'y': 1,
    },
) 

# fig2.show(config = {"responsive": True}) # displaying the figure
fig2.show() # displaying the figure
```

</details>

<figure id="fig-bar-visa-cost"><div>

<div class="outhtml"><div>                            <div id="7f785775-9318-4d21-a336-1b4512b65945" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("7f785775-9318-4d21-a336-1b4512b65945")) {                    Plotly.newPlot(                        "7f785775-9318-4d21-a336-1b4512b65945",                        [{"alignmentgroup":"True","hovertemplate":"source_region=Oceania\u003cbr\u003eAverage tourist visa cost ($)=%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Oceania","marker":{"color":"#F5DA29","pattern":{"shape":""}},"name":"Oceania","offsetgroup":"Oceania","orientation":"h","showlegend":true,"textposition":"auto","x":[24.235721094736842,36.29696432100313,33.04363579950187,36.0815582199683],"xaxis":"x","y":["Australia and New Zealand","Melanesia","Micronesia","Polynesia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Asia\u003cbr\u003eAverage tourist visa cost ($)=%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Asia","marker":{"color":"#7FA709","pattern":{"shape":""}},"name":"Asia","offsetgroup":"Asia","orientation":"h","showlegend":true,"textposition":"auto","x":[55.15137805066667,37.42232191786667,44.72967524698301,58.798402622682744,48.5868679872714],"xaxis":"x","y":["Central Asia","Eastern Asia","South-eastern Asia","Southern Asia","Western Asia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Europe\u003cbr\u003eAverage tourist visa cost ($)=%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Europe","marker":{"color":"#85D6D5","pattern":{"shape":""}},"name":"Europe","offsetgroup":"Europe","orientation":"h","showlegend":true,"textposition":"auto","x":[28.707008410359283,19.086854422890173,25.686382833663792,17.958424176911656],"xaxis":"x","y":["Eastern Europe","Northern Europe","Southern Europe","Western Europe"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Americas\u003cbr\u003eAverage tourist visa cost ($)=%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Americas","marker":{"color":"#EC6C92","pattern":{"shape":""}},"name":"Americas","offsetgroup":"Americas","orientation":"h","showlegend":true,"textposition":"auto","x":[35.82588366744395,31.607924741632655],"xaxis":"x","y":["Latin America and the Caribbean","Northern America"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Africa\u003cbr\u003eAverage tourist visa cost ($)=%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Africa","marker":{"color":"#6B3A09","pattern":{"shape":""}},"name":"Africa","offsetgroup":"Africa","orientation":"h","showlegend":true,"textposition":"auto","x":[57.5379591693584,52.096573148697594],"xaxis":"x","y":["Northern Africa","Sub-Saharan Africa"],"yaxis":"y","type":"bar"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"xaxis":{"anchor":"y","domain":[0.0,1.0],"title":{"text":"Average tourist visa cost ($)"}},"yaxis":{"anchor":"x","domain":[0.0,1.0],"title":{"text":"Subregion"},"categoryorder":"total ascending"},"legend":{"title":{"text":"Region"},"tracegroupgap":0,"orientation":"h","xanchor":"right","yanchor":"bottom","x":1,"y":1},"barmode":"relative","margin":{"t":90,"b":10},"title":{"font":{"style":"italic"},"text":"Average tourist visa costs per subregion","x":0.5,"y":0.95}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('7f785775-9318-4d21-a336-1b4512b65945');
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
<figcaption>Figure 3: Bar chart of average tourist visa costs from each subregion</figcaption></figure>

[Figure 3](#fig-bar-visa-cost) presents the same data as in [Figure 1](#fig-sankey) and [Figure 2](#fig-sankey-sorted), which is the average tourist visa costs from each area (only subregions in [Figure 3](#fig-bar-visa-cost)), grouped by region in different colors, while the bar chart ([Figure 3](#fig-bar-visa-cost)) can show the difference in value more clearly as compared to [Figure 2](#fig-sankey-sorted) since the length in [Figure 3](#fig-bar-visa-cost) (bar chart) are more distinguishable than the width of links in [Figure 1](#fig-sankey), which is also in line with Wilke’s (Wilke, 2019, 6) suggestion that bar chart could be more suitable for presenting variations in amount of value. It may be inferred from [Figure 1](#fig-sankey), [Figure 2](#fig-sankey-sorted) and [Figure 3](#fig-bar-visa-cost), that people in countries in well-developed areas (e.g., Western Europe) have to pay less to go abroad whereas those in underdeveloped countries in areas such as Southern Asia and Northern Africa should pay more to go abroad. Nevertheless, another variable ‘tourist_perdailyincome’ (see [Appendix](#appendix) for detailed description) is introduced to calculate the underlying *actual* data on the level of tourist visa costs when adjusted by the average daily income in each country (Recchi et al., 2021, p. 4).

<details class="fold"><summary>Code</summary>

```python
# Creating a bar chart to show average tourist visa cost per daily income
# in each subregion, namely, the average working days to afford a
# tourist visa from countries in each subregion.

fig3 = px.bar(
    bar_agg, x = 'tourist_perdailyincome', y = 'source_subregion',
    labels = dict( # assigning x and y labels
        tourist_perdailyincome = '''
            Average working days to afford tourist visa (day)
        ''', 
        source_subregion = 'Subregion',
    ),
    color = 'source_region', # grouping by region in different colors
    color_discrete_map = region_colors # assigning colors (previously defined)
)

# Updating layout properties of the figure
fig3.update_layout(
    # width=800, height=480,
    margin = dict(t = 90, b = 10),    # margin top & bottom
    title_text='''
        Average working days to afford tourist visa per subregion
    ''',
    title_x = 0.5, title_y = 0.95,    # location of the title
    titlefont = {'style': 'italic'},  # font style of the title
    yaxis = {'categoryorder': 'total ascending'}, # sort by values ascending
    legend = {
        'title':'Region',
        'orientation': 'h',  # horizontal oriented legend
        'xanchor': 'right',
        'yanchor': 'bottom', 
        'x': 1, 'y': 1,
    },
) 

# fig3.show(config = {"responsive": True}) # displaying the figure
fig3.show() # displaying the figure
```

</details>

<figure id="fig-bar-daily-income"><div>

<div class="outhtml"><div>                            <div id="cf477a58-1c64-4ca5-bba5-77fcdcb088bf" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("cf477a58-1c64-4ca5-bba5-77fcdcb088bf")) {                    Plotly.newPlot(                        "cf477a58-1c64-4ca5-bba5-77fcdcb088bf",                        [{"alignmentgroup":"True","hovertemplate":"source_region=Oceania\u003cbr\u003e\n            Average working days to afford tourist visa (day)\n        =%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Oceania","marker":{"color":"#F5DA29","pattern":{"shape":""}},"name":"Oceania","offsetgroup":"Oceania","orientation":"h","showlegend":true,"textposition":"auto","x":[0.2005039853274854,4.824704894733542,2.379314977336239,2.8599373613061223],"xaxis":"x","y":["Australia and New Zealand","Melanesia","Micronesia","Polynesia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Asia\u003cbr\u003e\n            Average working days to afford tourist visa (day)\n        =%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Asia","marker":{"color":"#7FA709","pattern":{"shape":""}},"name":"Asia","offsetgroup":"Asia","orientation":"h","showlegend":true,"textposition":"auto","x":[10.526927707266667,1.4475253045704082,6.955030501311658,14.32067324713263,3.4152695338872587],"xaxis":"x","y":["Central Asia","Eastern Asia","South-eastern Asia","Southern Asia","Western Asia"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Europe\u003cbr\u003e\n            Average working days to afford tourist visa (day)\n        =%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Europe","marker":{"color":"#85D6D5","pattern":{"shape":""}},"name":"Europe","offsetgroup":"Europe","orientation":"h","showlegend":true,"textposition":"auto","x":[1.947290187408982,0.23116511986179192,1.193155269769527,0.13552216956567656],"xaxis":"x","y":["Eastern Europe","Northern Europe","Southern Europe","Western Europe"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Americas\u003cbr\u003e\n            Average working days to afford tourist visa (day)\n        =%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Americas","marker":{"color":"#EC6C92","pattern":{"shape":""}},"name":"Americas","offsetgroup":"Americas","orientation":"h","showlegend":true,"textposition":"auto","x":[2.8964374789487386,0.18767488490864553],"xaxis":"x","y":["Latin America and the Caribbean","Northern America"],"yaxis":"y","type":"bar"},{"alignmentgroup":"True","hovertemplate":"source_region=Africa\u003cbr\u003e\n            Average working days to afford tourist visa (day)\n        =%{x}\u003cbr\u003eSubregion=%{y}\u003cextra\u003e\u003c\u002fextra\u003e","legendgroup":"Africa","marker":{"color":"#6B3A09","pattern":{"shape":""}},"name":"Africa","offsetgroup":"Africa","orientation":"h","showlegend":true,"textposition":"auto","x":[6.391340773939092,21.853693975094313],"xaxis":"x","y":["Northern Africa","Sub-Saharan Africa"],"yaxis":"y","type":"bar"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"xaxis":{"anchor":"y","domain":[0.0,1.0],"title":{"text":"\n            Average working days to afford tourist visa (day)\n        "}},"yaxis":{"anchor":"x","domain":[0.0,1.0],"title":{"text":"Subregion"},"categoryorder":"total ascending"},"legend":{"title":{"text":"Region"},"tracegroupgap":0,"orientation":"h","xanchor":"right","yanchor":"bottom","x":1,"y":1},"barmode":"relative","margin":{"t":90,"b":10},"title":{"font":{"style":"italic"},"text":"\n        Average working days to afford tourist visa per subregion\n    ","x":0.5,"y":0.95}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('cf477a58-1c64-4ca5-bba5-77fcdcb088bf');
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
<figcaption>Figure 4: Average working days to afford tourist visa per subregion</figcaption></figure>

As shown in [Figure 4](#fig-bar-daily-income), there are even more significant gaps between areas regarding their income-adjusted average tourist visa costs (i.e., average working days to afford a tourist visa), revealing a paradoxical global situation – the poorer a country, the more citizens in it should pay for tourist visas to go abroad.

### Choropleth {#choropleth}

#### Aggregating Data {#aggregating-data}

<details class="fold"><summary>Code</summary>

```python
# Aggregating data in order to draw the choropleth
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
# This method is used to sort the aggregated DataFrame by 'tourist_visa' 
# column, in descending order (ascending=False) (Pandas, 2024d).

#【.reset_index()】
# resetting index to make 'source_iso3' a regular column
```

</details>

#### Creating Choropleth {#creating-choropleth}

<details class="fold"><summary>Code</summary>

```python
# Creating a choropleth map to show average tourist visa cost in each country
fig4 = px.choropleth(
    choro_agg, 
    locations = 'source_iso3', # region identifiers for locations
    locationmode = 'ISO-3', # country codes
    color = 'tourist_visa', # map color by tourist visa costs
    hover_name = 'source', # hover: region name
    hover_data = 'tourist_visa', # hover: data
    color_continuous_scale = 'aggrnyl', # color scale for the choropleth
)

# Updating layout properties of the figure
fig4.update_layout(
    # width = 800, height = 500,
    title = 'Choropleth map of average tourist visa costs',
    margin = dict(t = 50, b = 0),
    title_x = 0.5, title_y = 0.95,  # location of the title
    title_font = {'style':'italic'},  # font style of the title
    coloraxis = dict(
        colorbar = dict(  # specify colorbar properties
            orientation = 'h',  # orientation of the colorbar: horizontal
            title = 'Average tourist visa cost ($)', # title of the colorbar
            xanchor = 'right', x = 1,
            yanchor = 'top', y = 1,
            len = 0.8, thickness = 16,  # length and thickness of the colorbar
        ),
    ),
)

# fig4.show(config = {"responsive": True}) # displaying the figure
fig4.show() # displaying the figure
```

</details>

<figure id="fig-choropleth"><div>

<div class="outhtml"><div>                            <div id="3951ea82-323a-440a-be1a-cddf09b4bad3" class="plotly-graph-div" style="height:525px; width:100%;"></div>            <script type="text/javascript">                require(["plotly"], function(Plotly) {                    window.PLOTLYENV=window.PLOTLYENV || {};                                    if (document.getElementById("3951ea82-323a-440a-be1a-cddf09b4bad3")) {                    Plotly.newPlot(                        "3951ea82-323a-440a-be1a-cddf09b4bad3",                        [{"coloraxis":"coloraxis","customdata":[[65.9276664979021],[65.40733548055556],[65.05316881388889],[64.79622436944445],[63.77694006344827],[62.99756247659574],[62.93291248413793],[62.7579199260274],[62.154668820833336],[62.033983144520555],[61.592168820833336],[61.55474033020134],[60.93360484383562],[60.615919373793105],[60.35319128513513],[59.94285143287671],[59.84252591292517],[59.80669004666666],[59.42915280273972],[59.3538103369863],[59.11929938648648],[59.002097341496594],[58.81137625986395],[58.769234994520545],[58.7224615554054],[58.36694803513513],[58.13425370993377],[57.9199199260274],[57.902704034437086],[57.7040152794702],[57.51466877006803],[57.46437539466667],[57.139495401333335],[57.135388727999995],[56.60559679215686],[56.38870871466667],[56.371042061333334],[56.35583494026846],[56.27657353197279],[56.22205539466666],[56.18076019084967],[56.17024639466667],[56.052535586184206],[56.03562623624161],[56.017708727999995],[56.00314835986394],[55.71537538133334],[55.43623887631579],[55.11616314899329],[55.075114610596025],[54.968405505426354],[54.96507391633987],[54.94965384275862],[54.70652557181208],[54.56729960592105],[54.377719937179485],[54.21939802818792],[54.12763837142857],[53.949061650331124],[53.58826454967742],[53.293432511258274],[53.170833176623375],[53.15682780129032],[52.93146352051282],[52.8593695821192],[52.843346402649004],[52.64885915714286],[52.507117132894734],[52.423589091612904],[52.15512290326797],[52.132066097435896],[51.83443705194805],[51.240330774172186],[50.80492407272727],[49.699722048],[49.682736907894736],[49.56725361419355],[49.33511313856209],[49.10814717536232],[49.00630465263158],[49.00231935906432],[48.973008676821195],[48.173705227096775],[47.83113018717948],[47.79082237553957],[47.478862974834435],[47.42158642987013],[47.22103993797468],[47.12310589090909],[46.397939057861635],[45.99319183670886],[45.83755466578947],[45.614892317419354],[45.523356368354435],[45.42134393032258],[45.3026686875817],[45.2160784089172],[44.940782],[44.89231167225806],[44.58257558881119],[44.271207110256405],[43.993234655345915],[42.848626306382975],[41.95710454615384],[41.526814001212124],[41.47689450429448],[41.26661062236025],[40.44673273205128],[40.413530638216564],[40.345435913207545],[39.434703164779876],[39.10287055897436],[38.97715916477988],[35.70901763647799],[35.6831769325],[34.95486834906832],[34.888731504402514],[34.66619944567901],[34.51202693875],[34.50785376666666],[34.43669757267081],[34.09911992049689],[33.169827988819875],[31.860284105625],[31.735373020125785],[31.523928720731707],[31.44408940125],[31.375903743558283],[31.360993252469136],[31.105331100621115],[30.75810126832298],[30.60958904109589],[30.53941294601227],[30.14520186181818],[30.005772934939756],[29.79444354237288],[29.670270184146343],[29.41393096909091],[29.285634971597634],[29.24493441840491],[29.07949881717791],[28.911879191411042],[28.420477482926827],[28.389325934523807],[27.246531989156626],[27.14499581939394],[26.981453092682923],[26.911816607831327],[26.88438975878788],[26.268038458536584],[26.022737267701864],[25.945868951497005],[25.87998986347305],[25.5264928754491],[25.520504851497005],[24.492107689411768],[24.449296148502995],[24.434848883529412],[24.37612459631902],[24.261587041420118],[23.982315739534883],[22.582107689411764],[22.398561352380952],[22.354972392941175],[21.404232953216372],[20.917645432183907],[20.899828353757226],[20.883816394186045],[20.78422141734104],[20.720637602312138],[20.714328918713452],[20.55878789132948],[20.46630234219653],[20.430794868965517],[20.342060647058823],[20.300408751162788],[19.82473112183908],[19.814001771264365],[19.550408751162788],[19.04746485406977],[18.714857255491328],[18.707358521637428],[18.509599455172413],[18.416687820930232],[18.413652500574713],[18.398116029714284],[18.39115783352601],[18.31403760115607],[18.251143670520232],[18.250386235632185],[18.159024742528736],[18.131042226589596],[17.922949741040462],[17.587689625433526],[17.56276650117647],[17.39115783352601],[17.258578277647057],[16.474074074074075],[0.0],[null]],"geo":"geo","hovertemplate":"\u003cb\u003e%{hovertext}\u003c\u002fb\u003e\u003cbr\u003e\u003cbr\u003esource_iso3=%{location}\u003cbr\u003etourist_visa=%{z}\u003cextra\u003e\u003c\u002fextra\u003e","hovertext":["Somalia","Afghanistan","Eritrea","Pakistan","Ethiopia","Iraq","Korea (Democratic People's Republic of)","Nepal","Palestine","Sudan","Syrian Arab Republic","Bangladesh","Lebanon","Djibouti","Libya","Iran (Islamic Republic of)","Yemen","Haiti","Congo (Democratic Republic of the)","Congo","Burundi","Comoros","Turkmenistan","Bhutan","Algeria","Chad","Timor-Leste","Jordan","Egypt","Cuba","Angola","Central African Republic","Sao Tome and Principe","Madagascar","Nigeria","Tajikistan","Cameroon","Viet Nam","Lao People's Democratic Republic","Mauritania","Guinea-Bissau","Myanmar","Liberia","Equatorial Guinea","Cambodia","Sri Lanka","Uzbekistan","Guinea","Gabon","Mongolia","Cayman Islands","Togo","Armenia","Rwanda","Dominican Republic","Morocco","Kyrgyzstan","Senegal","Mozambique","C\u00c3\u00b4te d'Ivoire","Philippines","Benin","Niger","Burkina Faso","Indonesia","China","Tunisia","Azerbaijan","Mali","Belarus","Cabo Verde","India","Saudi Arabia","Kazakhstan","Oman","Bolivia (Plurinational State of)","Thailand","Suriname","Turks and Caicos Islands","Bahrain","Namibia","Maldives","Zimbabwe","Ghana","Virgin Islands (British)","Kenya","Qatar","Guyana","Kuwait","Sierra Leone","Lesotho","Uganda","Tanzania","Gambia","Botswana","Eswatini","Malawi","Ecuador","Papua New Guinea","Bermuda","Zambia","Jamaica","Niue","Belize","Tonga","Russian Federation","Turkey","Macedonia (the former Yugoslav Republic of)","Fiji","South Africa","Albania","Georgia","Moldova (Republic of)","Bosnia and Herzegovina","Palau","Ukraine","Colombia","Honduras","Marshall Islands","Nicaragua","Guatemala","Micronesia (Federated States of)","El Salvador","Panama","Nauru","Macao","Croatia","Solomon Islands","Venezuela (Bolivarian Republic of)","Samoa","Cyprus","Serbia","Paraguay","Dominica","Peru","United States of America","Tuvalu","Costa Rica","United Arab Emirates","Kiribati","Vanuatu","Gibraltar","Antigua and Barbuda","Uruguay","Saint Lucia","Trinidad and Tobago","Seychelles","Mexico","Mauritius","Saint Vincent and the Grenadines","Israel","Argentina","Barbados","Saint Kitts and Nevis","Bahamas","Australia","Chile","Hong Kong","Brunei Darussalam","Brazil","New Zealand","Canada","Andorra","Korea (Republic of)","Bulgaria","Romania","Latvia","Hungary","Lithuania","Estonia","Poland","Slovenia","Greece","Japan","Malaysia","Slovakia","Czechia","Malta","United Kingdom of Great Britain and Northern Ireland","Italy","Iceland","San Marino","Netherlands","Austria","France","Belgium","Spain","Denmark","Portugal","Finland","Luxembourg","Sweden","Ireland","Norway","Switzerland","Germany","Singapore","Liechtenstein","Liechteinstein","Liechtenstrin"],"locationmode":"ISO-3","locations":["SOM","AFG","ERI","PAK","ETH","IRQ","PRK","NPL","PSE","SDN","SYR","BGD","LBN","DJI","LBY","IRN","YEM","HTI","COD","COG","BDI","COM","TKM","BTN","DZA","TCD","TLS","JOR","EGY","CUB","AGO","CAF","STP","MDG","NGA","TJK","CMR","VNM","LAO","MRT","GNB","MMR","LBR","GNQ","KHM","LKA","UZB","GIN","GAB","MNG","CYM","TGO","ARM","RWA","DOM","MAR","KGZ","SEN","MOZ","CIV","PHL","BEN","NER","BFA","IDN","CHN","TUN","AZE","MLI","BLR","CPV","IND","SAU","KAZ","OMN","BOL","THA","SUR","TCA","BHR","NAM","MDV","ZWE","GHA","VGB","KEN","QAT","GUY","KWT","SLE","LSO","UGA","TZA","GMB","BWA","SWZ","MWI","ECU","PNG","BMU","ZMB","JAM","NIU","BLZ","TON","RUS","TUR","MKD","FJI","ZAF","ALB","GEO","MDA","BIH","PLW","UKR","COL","HND","MHL","NIC","GTM","FSM","SLV","PAN","NRU","MAC","HRV","SLB","VEN","WSM","CYP","SRB","PRY","DMA","PER","USA","TUV","CRI","ARE","KIR","VUT","GIB","ATG","URY","LCA","TTO","SYC","MEX","MUS","VCT","ISR","ARG","BRB","KNA","BHS","AUS","CHL","HKG","BRN","BRA","NZL","CAN","AND","KOR","BGR","ROU","LVA","HUN","LTU","EST","POL","SVN","GRC","JPN","MYS","SVK","CZE","MLT","GBR","ITA","ISL","SMR","NLD","AUT","FRA","BEL","ESP","DNK","PRT","FIN","LUX","SWE","IRL","NOR","CHE","DEU","SGP","LIE","LIE","LIE"],"name":"","z":[65.9276664979021,65.40733548055556,65.05316881388889,64.79622436944445,63.77694006344827,62.99756247659574,62.93291248413793,62.7579199260274,62.154668820833336,62.033983144520555,61.592168820833336,61.55474033020134,60.93360484383562,60.615919373793105,60.35319128513513,59.94285143287671,59.84252591292517,59.80669004666666,59.42915280273972,59.3538103369863,59.11929938648648,59.002097341496594,58.81137625986395,58.769234994520545,58.7224615554054,58.36694803513513,58.13425370993377,57.9199199260274,57.902704034437086,57.7040152794702,57.51466877006803,57.46437539466667,57.139495401333335,57.135388727999995,56.60559679215686,56.38870871466667,56.371042061333334,56.35583494026846,56.27657353197279,56.22205539466666,56.18076019084967,56.17024639466667,56.052535586184206,56.03562623624161,56.017708727999995,56.00314835986394,55.71537538133334,55.43623887631579,55.11616314899329,55.075114610596025,54.968405505426354,54.96507391633987,54.94965384275862,54.70652557181208,54.56729960592105,54.377719937179485,54.21939802818792,54.12763837142857,53.949061650331124,53.58826454967742,53.293432511258274,53.170833176623375,53.15682780129032,52.93146352051282,52.8593695821192,52.843346402649004,52.64885915714286,52.507117132894734,52.423589091612904,52.15512290326797,52.132066097435896,51.83443705194805,51.240330774172186,50.80492407272727,49.699722048,49.682736907894736,49.56725361419355,49.33511313856209,49.10814717536232,49.00630465263158,49.00231935906432,48.973008676821195,48.173705227096775,47.83113018717948,47.79082237553957,47.478862974834435,47.42158642987013,47.22103993797468,47.12310589090909,46.397939057861635,45.99319183670886,45.83755466578947,45.614892317419354,45.523356368354435,45.42134393032258,45.3026686875817,45.2160784089172,44.940782,44.89231167225806,44.58257558881119,44.271207110256405,43.993234655345915,42.848626306382975,41.95710454615384,41.526814001212124,41.47689450429448,41.26661062236025,40.44673273205128,40.413530638216564,40.345435913207545,39.434703164779876,39.10287055897436,38.97715916477988,35.70901763647799,35.6831769325,34.95486834906832,34.888731504402514,34.66619944567901,34.51202693875,34.50785376666666,34.43669757267081,34.09911992049689,33.169827988819875,31.860284105625,31.735373020125785,31.523928720731707,31.44408940125,31.375903743558283,31.360993252469136,31.105331100621115,30.75810126832298,30.60958904109589,30.53941294601227,30.14520186181818,30.005772934939756,29.79444354237288,29.670270184146343,29.41393096909091,29.285634971597634,29.24493441840491,29.07949881717791,28.911879191411042,28.420477482926827,28.389325934523807,27.246531989156626,27.14499581939394,26.981453092682923,26.911816607831327,26.88438975878788,26.268038458536584,26.022737267701864,25.945868951497005,25.87998986347305,25.5264928754491,25.520504851497005,24.492107689411768,24.449296148502995,24.434848883529412,24.37612459631902,24.261587041420118,23.982315739534883,22.582107689411764,22.398561352380952,22.354972392941175,21.404232953216372,20.917645432183907,20.899828353757226,20.883816394186045,20.78422141734104,20.720637602312138,20.714328918713452,20.55878789132948,20.46630234219653,20.430794868965517,20.342060647058823,20.300408751162788,19.82473112183908,19.814001771264365,19.550408751162788,19.04746485406977,18.714857255491328,18.707358521637428,18.509599455172413,18.416687820930232,18.413652500574713,18.398116029714284,18.39115783352601,18.31403760115607,18.251143670520232,18.250386235632185,18.159024742528736,18.131042226589596,17.922949741040462,17.587689625433526,17.56276650117647,17.39115783352601,17.258578277647057,16.474074074074075,0.0,null],"type":"choropleth"}],                        {"template":{"data":{"histogram2dcontour":[{"type":"histogram2dcontour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"choropleth":[{"type":"choropleth","colorbar":{"outlinewidth":0,"ticks":""}}],"histogram2d":[{"type":"histogram2d","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmap":[{"type":"heatmap","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"heatmapgl":[{"type":"heatmapgl","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"contourcarpet":[{"type":"contourcarpet","colorbar":{"outlinewidth":0,"ticks":""}}],"contour":[{"type":"contour","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"surface":[{"type":"surface","colorbar":{"outlinewidth":0,"ticks":""},"colorscale":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]]}],"mesh3d":[{"type":"mesh3d","colorbar":{"outlinewidth":0,"ticks":""}}],"scatter":[{"fillpattern":{"fillmode":"overlay","size":10,"solidity":0.2},"type":"scatter"}],"parcoords":[{"type":"parcoords","line":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolargl":[{"type":"scatterpolargl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"bar":[{"error_x":{"color":"#2a3f5f"},"error_y":{"color":"#2a3f5f"},"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"bar"}],"scattergeo":[{"type":"scattergeo","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterpolar":[{"type":"scatterpolar","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"histogram":[{"marker":{"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"histogram"}],"scattergl":[{"type":"scattergl","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatter3d":[{"type":"scatter3d","line":{"colorbar":{"outlinewidth":0,"ticks":""}},"marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattermapbox":[{"type":"scattermapbox","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scatterternary":[{"type":"scatterternary","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"scattercarpet":[{"type":"scattercarpet","marker":{"colorbar":{"outlinewidth":0,"ticks":""}}}],"carpet":[{"aaxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"baxis":{"endlinecolor":"#2a3f5f","gridcolor":"white","linecolor":"white","minorgridcolor":"white","startlinecolor":"#2a3f5f"},"type":"carpet"}],"table":[{"cells":{"fill":{"color":"#EBF0F8"},"line":{"color":"white"}},"header":{"fill":{"color":"#C8D4E3"},"line":{"color":"white"}},"type":"table"}],"barpolar":[{"marker":{"line":{"color":"#E5ECF6","width":0.5},"pattern":{"fillmode":"overlay","size":10,"solidity":0.2}},"type":"barpolar"}],"pie":[{"automargin":true,"type":"pie"}]},"layout":{"autotypenumbers":"strict","colorway":["#636efa","#EF553B","#00cc96","#ab63fa","#FFA15A","#19d3f3","#FF6692","#B6E880","#FF97FF","#FECB52"],"font":{"color":"#2a3f5f"},"hovermode":"closest","hoverlabel":{"align":"left"},"paper_bgcolor":"white","plot_bgcolor":"#E5ECF6","polar":{"bgcolor":"#E5ECF6","angularaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"radialaxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"ternary":{"bgcolor":"#E5ECF6","aaxis":{"gridcolor":"white","linecolor":"white","ticks":""},"baxis":{"gridcolor":"white","linecolor":"white","ticks":""},"caxis":{"gridcolor":"white","linecolor":"white","ticks":""}},"coloraxis":{"colorbar":{"outlinewidth":0,"ticks":""}},"colorscale":{"sequential":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"sequentialminus":[[0.0,"#0d0887"],[0.1111111111111111,"#46039f"],[0.2222222222222222,"#7201a8"],[0.3333333333333333,"#9c179e"],[0.4444444444444444,"#bd3786"],[0.5555555555555556,"#d8576b"],[0.6666666666666666,"#ed7953"],[0.7777777777777778,"#fb9f3a"],[0.8888888888888888,"#fdca26"],[1.0,"#f0f921"]],"diverging":[[0,"#8e0152"],[0.1,"#c51b7d"],[0.2,"#de77ae"],[0.3,"#f1b6da"],[0.4,"#fde0ef"],[0.5,"#f7f7f7"],[0.6,"#e6f5d0"],[0.7,"#b8e186"],[0.8,"#7fbc41"],[0.9,"#4d9221"],[1,"#276419"]]},"xaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"yaxis":{"gridcolor":"white","linecolor":"white","ticks":"","title":{"standoff":15},"zerolinecolor":"white","automargin":true,"zerolinewidth":2},"scene":{"xaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"yaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2},"zaxis":{"backgroundcolor":"#E5ECF6","gridcolor":"white","linecolor":"white","showbackground":true,"ticks":"","zerolinecolor":"white","gridwidth":2}},"shapedefaults":{"line":{"color":"#2a3f5f"}},"annotationdefaults":{"arrowcolor":"#2a3f5f","arrowhead":0,"arrowwidth":1},"geo":{"bgcolor":"white","landcolor":"#E5ECF6","subunitcolor":"white","showland":true,"showlakes":true,"lakecolor":"white"},"title":{"x":0.05},"mapbox":{"style":"light"},"margin":{"b":0,"l":0,"r":0,"t":30}}},"geo":{"domain":{"x":[0.0,1.0],"y":[0.0,1.0]},"center":{}},"coloraxis":{"colorbar":{"title":{"text":"Average tourist visa cost ($)"},"orientation":"h","xanchor":"right","x":1,"yanchor":"top","y":1,"len":0.8,"thickness":16},"colorscale":[[0.0,"rgb(36, 86, 104)"],[0.16666666666666666,"rgb(15, 114, 121)"],[0.3333333333333333,"rgb(13, 143, 129)"],[0.5,"rgb(57, 171, 126)"],[0.6666666666666666,"rgb(110, 197, 116)"],[0.8333333333333334,"rgb(169, 220, 103)"],[1.0,"rgb(237, 239, 93)"]]},"legend":{"tracegroupgap":0},"margin":{"t":50,"b":0},"title":{"text":"Choropleth map of average tourist visa costs","x":0.5,"y":0.95,"font":{"style":"italic"}}},                        {"responsive": true}                    ).then(function(){
var gd = document.getElementById('3951ea82-323a-440a-be1a-cddf09b4bad3');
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
<figcaption>Figure 5: Choropleth map of average tourist visa costs</figcaption></figure>

Furthermore, we may gain insights by moving from the sub-region level to the country level. [Figure 5](#fig-choropleth) provides information about the distribution of average tourist visa costs in specific countries around the world, which varies with the continuous color indicator. According to Wilke (2019) [p. 173], as for choropleth, it is typically accepted that dark-colored background areas in the maps behave better in visibility than light-colored background areas for webpages. [Figure 5](#fig-choropleth) thus employs a color map with dark-colored background areas, where the color gradually fades with the value increasing (Plotly, 2024).

## Reflection and Possible Improvements {#reflection-and-possible-improvements}

There is still space for improvement in this project. For instance, it only discussed one category of visa – tourist visa. Other types of visas could be included to gain more insights into nuanced variation. In addition, the color bar of the choropleth ([Figure 5](#fig-choropleth)) may be refined by binned continuous color scales, because continuous color scales seem not easy to recognise specific color values and match them with areas in the map (Wilke, 2019, pp. 174–175).

## Conclusion {#conclusion}

In conclusion, this project visualizes and analyses data about global tourist visa costs in different areas, revealing the paradoxical situation that the richer a country, the less tourist fee nationals in it need to pay to go abroad.

## References {#references .unnumbered}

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

## Appendix: Dataset Information {#appendix .unnumbered}

**This appendix contains additional information about the dataset used in this project (the Global Visa Cost Dataset v1.1), including introduction of the dataset and detailed description of variables.**

### Global Visa Cost Dataset {#global-visa-cost-dataset .unnumbered}

The Global Visa Cost Dataset, created by researchers from the European University Institute's Migration Policy Centre, provides comprehensive data on visa costs for seven categories between country pairs in 2019. The dataset was developed through manual data collection primarily from official government websites and consulates.

Visa costs are coded in the following categories: tourist, student, business, work, family reunification, transit, and other motives, recorded in US dollars.

For countries where information was not available in English, French, Spanish, Arabic, Italian or Russian, a translation website was used to obtain the necessary information from the primary language of the country.

Several countries, including Palestine and the Syrian Arab Republic, are not coded due to a lack of information about travel access to their territory. Some countries needed a second round of visa cost checks due to difficulties in finding the information about their visa policy and visa requirements. In the case of many country pairs, there is visa policy information but there is no indication of the actual visa costs. For instance, Nauru in Oceania required a particularly engaging search to retrieve an official document on Immigration Regulations of January 2014, where the actual visa categories and costs are mentioned. This information is not indicated in any other official online source. For country pairs where information is not available in the dataset, missing values are introduced.

### Variable Description {#variable-description .unnumbered}

#### Variables: Countries and Regions {#variables-countries-and-regions .unnumbered}

These variables represent the countries and regions of origin and destination, where 'region' refers to the continent a country is located in, and 'subregion' refers to sub-regions within continents.

> **source:** Country of origin\
> **target:** Country of destination\
> **source_iso3:** ISO3 code of country of origin\
> **target_iso3:** ISO3 code of country of destination

> **source_region:** World region country of origin is located in\
> **target_region:** World region country of destination is located in\
> **source_subregion:** World sub-region country of destination is located in\
> **target_subregion:** World sub-region country of destination is located in

*Note: Regions and sub-regions are based on the UN M.49 GeoScheme.*

#### Variables: Visa Costs to the Target Countries {#variables-visa-costs-to-the-target-countries .unnumbered}

These variables are visa costs to the target countries from the source countries based on the official visa policies and visa requirements of the target countries in 2019, measured in US dollars.

> **tourist_visa:** Tourist visa costs (in USD)\
> **student_visa:** Student visa costs (in USD)\
> **business_visa:** Business visa costs (in USD)\
> **work_visa:** Work visa costs (in USD)\
> **family_reunification_visa:** Family reunification visa costs (in USD)\
> **transit_visa:** Transit visa costs (in USD)\
> **other_motives_visa:** Other motives visa costs (in USD)

#### Variables: Average Working Days to Pay Visa Costs {#variables-average-working-days-to-pay-visa-costs .unnumbered}

These variables estimates how many days people in the source countries have to work on average to be able to afford a visa to the target countries, measured in days.

> **tourist_perdailyincome:** Tourist visa costs (in average daily incomes)\
> **student_perdailyincome:** Student visa costs (in average daily incomes)\
> **business_perdailyincome:** Business visa costs (in average daily incomes)\
> **work_perdailyincome:** Work visa costs (in average daily incomes)\
> **family_perdailyincome:** Family reunification costs (in average daily incomes)\
> **transit_perdailyincome:** Transit visa costs (in average daily incomes)\
> **other_perdailyincome:** Other motives visa costs (in average daily incomes)

*Note: The authors used the GNI per capita as an approximation of the mean income of the average person in a country to calculate what the real costs of visas may be like. Information about GNI per capita are from World Bank (2019), which is available at: [https://data.worldbank.org/indicator/NY.GNP.PCAP.CD](https://data.worldbank.org/indicator/NY.GNP.PCAP.CD) .*

#### Variable: Updates Compared to the Previous Version {#variable-updates-compared-to-the-previous-version .unnumbered}

This variable indicates updates to the previous version of the dataset.

> **updated:** 1 if value was added/altered in the November 2020 update of the dataset from version 1.0 to version 1.1

*Note: Updates in version 1.1 compared to version 1.0 include corrections, additional data for numerous countries, and a new variable 'updated' to track changes. This project only used the updated version (version 1.1) of the dataset.*
