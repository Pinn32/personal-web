---
title: Multivariate Plots
date: '2024-10-27'
description: 'Use Seaborn to create multivariate visualizations: scatter plots, line
  pots, heatmaps, joint plots, facet grids, etc.'
tags:
- Python
- FacetGrid
- Heatmap
cover: cover.png
aliases:
- /tutorials/multivariate-plots/
---

<details class="fold"><summary>Environment and Versions</summary>

```python
python==3.12
pandas==2.2.2
matplotlib==3.9.x
seaborn==0.13.2
```

</details>

## Multivariate Data {#multivariate-data}

**"Tidy/flat" tabular data:** Each row is one **observation** (also called instance or record), and each column is one **variable** (also called attribute, feature, or parameter).

Typically, **multivariate** refers to data with more than two variables — a multivariate plot generally uses three or more columns from the original DataFrame.

When creating a bar chart, in addition to the x and y variables, you can also set the `hue` parameter to include a third variable. For example, [Figure 1](#fig-bar-variables) includes three variables: `'island'`, `'body_mass_g'`, and `'sex'`.

```python
# import libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
```

```python
# load example dataset from Seaborn
df = sns.load_dataset('penguins')
```

```python
sns.barplot(df, x='island', y='body_mass_g', hue='sex')
plt.show()
```

<figure id="fig-bar-variables" style="max-width:602px"><img src="./index_files/figure-html/fig-bar-variables-output-1.png" alt="Bar chart with three variables" loading="lazy"><figcaption>Figure 1: Bar chart with three variables</figcaption></figure>

However, some chart types do not support setting `x`, `y`, and `hue` all at once. For example, a histogram only supports `x` and `hue` (see [Figure 2](#fig-histogram-variables)): the x-axis shows distribution intervals of flipper length, and the y-axis shows the number of penguins in each interval, involving only two variables.

```python
sns.histplot(data=df, x='flipper_length_mm', hue='island')
plt.show()
```

<figure id="fig-histogram-variables" style="max-width:585px"><img src="./index_files/figure-html/fig-histogram-variables-output-1.png" alt="Histogram with two variables" loading="lazy"><figcaption>Figure 2: Histogram with two variables</figcaption></figure>

## Facet Grid {#facet-grid}

A facet grid (FacetGrid) is a common method for displaying multivariate data. Several small charts (facets) are arranged in a grid to form a facet grid. If you want to display a histogram while also showing more than two variables, you can use a facet grid.

The method for creating a facet grid with Seaborn is as follows:

```python
# create an empty facet grid
g = sns.FacetGrid(
    data=df,
    col='sex',    # creates one column per unique value of 'sex'
    row='island', # 'island' has three values, creating three rows
)
plt.show()
```

<figure id="fig-empty-facetgrid" style="max-width:566px"><img src="./index_files/figure-html/fig-empty-facetgrid-output-1.png" alt="Empty 3×2 facet grid" loading="lazy"><figcaption>Figure 3: Empty 3×2 facet grid</figcaption></figure>

As shown in [Figure 3](#fig-empty-facetgrid), we created a 3×2 facet grid, but it is currently empty. Use the `.map_dataframe()` method to specify the content to fill in.

```python
# fill the complete facet grid

# Step 1: create facet grid
g = sns.FacetGrid(
    data=df,
    col='sex',
    row='island',
    hue='species',
)

# Step 2: fill with histograms
g.map_dataframe(
    sns.histplot,
    x='flipper_length_mm',
    stat='density',    # sum of bar areas equals 1 for each group
    common_norm=False, # each color normalized independently within each facet
)

# Step 3: add and adjust legend
g.add_legend()
sns.move_legend(
    g,
    loc='lower center',
    bbox_to_anchor=(0.5, 1),
    ncol=3,  # number of legend columns
)
plt.show()
```

<figure id="fig-filled-facetgrid" style="max-width:559px"><img src="./index_files/figure-html/fig-filled-facetgrid-output-1.png" alt="Filled facet grid" loading="lazy"><figcaption>Figure 4: Filled facet grid</figcaption></figure>

**stat and common_norm**
`stat='density'` uses frequency density for plotting, so the total area of all bars in the histogram sums to 1. `common_norm=False` is used alongside `stat`, meaning each color's bars within the same facet are normalized independently, rather than all colors being normalized together.

**loc and bbox_to_anchor**
Setting both parameters together positions the lower-center edge of the legend at coordinates (0.5, 1) of the entire grid figure. If only `loc='lower center'` is set, the legend will be placed at the lower center of the grid figure directly.

As shown in [Figure 4](#fig-filled-facetgrid), the facet grid separates rows by island, columns by sex, and colors by species, simultaneously displaying four variables (flipper length, island, sex, species). Splitting by rows and columns allows two additional discrete variables; color differentiation can add one more discrete variable.

> Note: Because of how rows and columns work, facet grids can only add discrete variables. To facet by a continuous variable, first bin it into intervals and save as a new discrete variable column, then use the facet grid for row or column splitting.

**Consistent Axis Ranges**
When displaying multiple subplots together, each subplot should have the same axis range, because readers tend to assume that axis ranges are consistent across panels — inconsistency can lead to misinterpretation [(Wilke, 2019, pp. 257-258)](https://clauswilke.com/dataviz/multi-panel-figures.html#small-multiples).

In [Figure 5](#fig-ba-degrees-variable-y-lims), each subplot has a different y-axis range, which is easy to misread. Changing to [Figure 6](#fig-ba-degrees-fixed-y-lims) with consistent axis ranges across all subplots reduces reading difficulty.

<figure id="fig-ba-degrees-variable-y-lims"><a href="https://clauswilke.com/dataviz/multi-panel-figures.html#fig:BA-degrees-variable-y-lims"><img src="https://clauswilke.com/dataviz/multi-panel_figures_files/figure-html/BA-degrees-variable-y-lims-1.png" alt="Counter-example: inconsistent axis ranges (Wilke, 2019, p. 258)" loading="lazy"></a><figcaption>Figure 5: Counter-example: inconsistent axis ranges (Wilke, 2019, p. 258)</figcaption></figure>

<figure id="fig-ba-degrees-fixed-y-lims"><a href="https://clauswilke.com/dataviz/multi-panel-figures.html#fig:BA-degrees-fixed-y-lims"><img src="https://clauswilke.com/dataviz/multi-panel_figures_files/figure-html/BA-degrees-fixed-y-lims-1.png" alt="Improved version: consistent axis ranges (Wilke, 2019, p. 259)" loading="lazy"></a><figcaption>Figure 6: Improved version: consistent axis ranges (Wilke, 2019, p. 259)</figcaption></figure>

## Scatter Plot {#scatter-plot}

### Distinguishing Scatter Plots from Point Plots {#distinguishing-scatter-plots-from-point-plots}

Before creating scatter plots, it is important to distinguish between **scatter plots** and **point plots**.

> Note: Point plots are also called dot plots [(Wilke, 2019, p.43)](https://clauswilke.com/dataviz/directory-of-visualizations.html#directory-uncertainty). The following distinction between scatter plots and point plots is based on the Seaborn library and may differ in other contexts.

**A point plot** can function similarly to a bar chart: the vertical line at each point is equivalent to a bar in a bar chart, and the point corresponds to the midpoint of the top edge of each bar. Like a bar chart, a point plot can be used for category-amount charts (see [Figure 7](#fig-pointplot-category-amount) and [Figure 8](#fig-barplot-category-amount)):

```python
sns.pointplot(
    data=df, x='species', y='bill_length_mm',
    linestyles='none',  # no lines connecting points
)
plt.show()
```

<figure id="fig-pointplot-category-amount" style="max-width:585px"><img src="./index_files/figure-html/fig-pointplot-category-amount-output-1.png" alt="Point plot: penguin species vs. bill length (black lines are error bars)" loading="lazy"><figcaption>Figure 7: Point plot: penguin species vs. bill length (black lines are error bars)</figcaption></figure>

```python
sns.barplot(data=df, x='species', y='bill_length_mm')
plt.show()
```

<figure id="fig-barplot-category-amount" style="max-width:585px"><img src="./index_files/figure-html/fig-barplot-category-amount-output-1.png" alt="Bar chart: penguin species vs. bill length (black lines are error bars)" loading="lazy"><figcaption>Figure 8: Bar chart: penguin species vs. bill length (black lines are error bars)</figcaption></figure>

As shown in [Figure 7](#fig-pointplot-category-amount) and [Figure 8](#fig-barplot-category-amount), both point plots and bar charts can represent category-amount relationships. One key difference is that the amount axis in a bar chart must start at 0, while a point plot does not. Both point plots and bar charts only show the mean of the y-axis values (or other statistics such as the median), with each x-axis value corresponding to only one y-axis value.

**A scatter plot** displays every individual data point (see [Figure 9](#fig-scatterplot-category-amount)):

```python
sns.scatterplot(data=df, x='species', y='bill_length_mm')
plt.show()
```

<figure id="fig-scatterplot-category-amount" style="max-width:585px"><img src="./index_files/figure-html/fig-scatterplot-category-amount-output-1.png" alt="Scatter plot: category-amount (shows all data points, not averages)" loading="lazy"><figcaption>Figure 9: Scatter plot: category-amount (shows all data points, not averages)</figcaption></figure>

In a scatter plot, each x-axis value can correspond to multiple y-axis values, while in a point plot each x-axis value corresponds to only one y-axis value.

Scatter plots are commonly used to explore the relationship between two (or more) variables and to examine whether correlations exist, primarily between two continuous numeric variables. The x-axis of a scatter plot is therefore usually ratio data, with tick marks automatically displayed as a continuous numeric range (see [Figure 10](#fig-scatterplot-ratio-ratio)):

```python
sns.scatterplot(
    data=df, x='bill_length_mm', y='bill_depth_mm',
    alpha=0.7,  # semi-transparent to reveal point clustering
)
plt.show()
```

<figure id="fig-scatterplot-ratio-ratio" style="max-width:585px"><img src="./index_files/figure-html/fig-scatterplot-ratio-ratio-output-1.png" alt="Scatter plot: penguin bill length vs. bill depth (ratio-ratio)" loading="lazy"><figcaption>Figure 10: Scatter plot: penguin bill length vs. bill depth (ratio-ratio)</figcaption></figure>

> Note: Using transparency helps reveal point clustering, but if a gradient color is already used to differentiate a variable (as in [Figure 14](#fig-scatter-continuous-variables)), transparency should not be applied.

When a **point plot** uses ratio data as the x-axis, each point maps to a specific tick mark, as shown in [Figure 11](#fig-pointplot-ratio-ratio):

```python
sns.pointplot(
    data=df, x='bill_length_mm', y='bill_depth_mm',
    linestyle='none', errorbar=None, alpha=0.7,
)
plt.show()
```

<figure id="fig-pointplot-ratio-ratio" style="max-width:598px"><img src="./index_files/figure-html/fig-pointplot-ratio-ratio-output-1.png" alt="Point plot: ratio variable on x-axis" loading="lazy"><figcaption>Figure 11: Point plot: ratio variable on x-axis</figcaption></figure>

> Note: Although the point distribution in [Figure 10](#fig-scatterplot-ratio-ratio) and [Figure 11](#fig-pointplot-ratio-ratio) looks similar, each x-axis value in a point plot has exactly one corresponding point, while a scatter plot can have multiple. Also, `sns.pointplot()` does not support adjusting point size, while `sns.scatterplot()` does.

Therefore, **point plots are not suitable when the x-axis is continuous data with too many tick marks**; they work best **when the x-axis is discrete data** with a limited number of categories. **Scatter plots** are the opposite — better suited for ratio-ratio data.

Another feature of point plots is that points can be connected with lines, which is appropriate when the x-axis uses ordinal or interval data. For example, in [Figure 12](#fig-pointplot-interval-ratio), year is interval data and the connecting lines show passenger trends over time; in [Figure 7](#fig-pointplot-category-amount), the x-axis represents penguin species (nominal data) where order is meaningless, so lines are not drawn.

This type of point plot becomes very similar to a line plot, which we will continue to discuss in [Line Plot](#sec-line-plot).

```python
flights = sns.load_dataset('flights')
sns.pointplot(data=flights, x='year', y='passengers')
plt.show()
```

<figure id="fig-pointplot-interval-ratio" style="max-width:593px"><img src="./index_files/figure-html/fig-pointplot-interval-ratio-output-1.png" alt="Point plot: year vs. passenger count (interval-ratio)" loading="lazy"><figcaption>Figure 12: Point plot: year vs. passenger count (interval-ratio)</figcaption></figure>

### Multivariate Scatter Plot {#multivariate-scatter-plot}

In addition to the two continuous variables on the x and y axes, other variables can be introduced by setting parameters such as `hue` (point color), `size` (point size), and `style` (point shape). `hue` and `size` can be applied to either continuous or discrete variables; `style` can only be applied to discrete variables, because point shapes cannot vary continuously (in Seaborn).

For example, [Figure 13](#fig-scatter-discrete-variables) introduces three discrete variables simultaneously:

```python
ax = sns.scatterplot(
    data=df, x='bill_length_mm', y='bill_depth_mm',
    hue='sex',
    size='island',
    style='species',
)
sns.move_legend(ax, loc='upper left', bbox_to_anchor=(1, 1))
plt.show()
```

<figure id="fig-scatter-discrete-variables" style="max-width:705px"><img src="./index_files/figure-html/fig-scatter-discrete-variables-output-1.png" alt="Adding three discrete variables: hue &amp; size &amp; style" loading="lazy"><figcaption>Figure 13: Adding three discrete variables: hue &amp; size &amp; style</figcaption></figure>

In [Figure 13](#fig-scatter-discrete-variables), in addition to the two continuous variables on the axes (bill length and bill depth), three discrete variables are encoded (sex, island, and species). Similarly, [Figure 14](#fig-scatter-continuous-variables) introduces two continuous variables:

```python
ax = sns.scatterplot(
    data=df, x='bill_length_mm', y='bill_depth_mm',
    hue='flipper_length_mm',
    size='body_mass_g',
)
sns.move_legend(ax, loc='upper left', bbox_to_anchor=(1, 1))
plt.show()
```

<figure id="fig-scatter-continuous-variables" style="max-width:764px"><img src="./index_files/figure-html/fig-scatter-continuous-variables-output-1.png" alt="Adding two continuous variables: hue &amp; size (gradient color used, avoid transparency)" loading="lazy"><figcaption>Figure 14: Adding two continuous variables: hue &amp; size (gradient color used, avoid transparency)</figcaption></figure>

> Note: Although `hue` and `size` can be applied to continuous variables, their legends are not strictly continuous.

See [Table 1](#tbl-scatter-vs-facetgrid) for a comparison of **multivariate scatter plots and facet grids**:

<p class="tblcap" id="tbl-scatter-vs-facetgrid">Table 1: Comparison of multivariate scatter plots and facet grids</p>

| Dimension | Multivariate Scatter Plot | Facet Grid |
|:---|:---:|:---:|
| View | Global, all points in one coordinate system | Split into panels for easy subplot comparison |
| Space | Compact, only one chart needed | Larger, requires multiple subplots |
| Continuous variables | Can be added directly with auto-generated legend | Requires manual binning into a new discrete variable |
| Visual complexity | Information concentrated, may feel crowded | Each subplot is independent, lower reading burden |
| Legend reliance | Requires repeatedly consulting the legend | Subplot titles explain directly |

To make scatter plots easier to read, it is recommended to **use both color and shape to distinguish the same variable** [(Wilke, 2019, pp.243-247)](https://clauswilke.com/dataviz/redundant-coding.html#designing-legends-with-redundant-coding), as in [Figure 15](#fig-scatter-hue-style-island):

```python
ax = sns.scatterplot(
    data=df, x='bill_length_mm', y='bill_depth_mm',
    hue='island',
    style='island',
)
sns.move_legend(ax, loc='upper left', bbox_to_anchor=(1, 1))
plt.show()
```

<figure id="fig-scatter-hue-style-island" style="max-width:705px"><img src="./index_files/figure-html/fig-scatter-hue-style-island-output-1.png" alt="hue+style both control the same variable (island)" loading="lazy"><figcaption>Figure 15: hue+style both control the same variable (island)</figcaption></figure>

Furthermore, **avoid using both `style` and `size` to control two different variables in the same chart**, because when shapes differ, size differences become harder to perceive (see [Figure 16](#fig-scatter-size-flipper)):

```python
ax = sns.scatterplot(
    data=df, x='bill_length_mm', y='bill_depth_mm',
    hue='island',
    style='island',
    size='flipper_length_mm',
)
sns.move_legend(ax, loc='upper left', bbox_to_anchor=(1, 1))
plt.show()
```

<figure id="fig-scatter-size-flipper" style="max-width:764px"><img src="./index_files/figure-html/fig-scatter-size-flipper-output-1.png" alt="hue+style control island, size controls flipper length separately" loading="lazy"><figcaption>Figure 16: hue+style control island, size controls flipper length separately</figcaption></figure>

**Other notes:**

- When using color, try to accommodate color-vision-impaired readers by choosing colors with **clearly distinct differences in both hue and lightness**.
- When there are too many data points, it is not recommended to display markers in a line plot.

These details will be further discussed in [Section 4](#sec-line-plot).

### Logarithmic Scale {#logarithmic-scale}

**A logarithmic scale** is a nonlinear measurement scale used for data with a wide range of values, such as the Richter scale, acoustic volume, optical intensity, and solution pH. When plotting such data, the axis can be set to a logarithmic scale (the default is a linear scale — for example, the x-axis tick marks 35, 40, 45, 50 in [Figure 10](#fig-scatterplot-ratio-ratio) increase linearly), making otherwise crowded data points more evenly distributed and easier to observe ([Wikipedia - Logarithmic scale](https://en.wikipedia.org/wiki/Logarithmic_scale)).

[Wilke (2019, p.17)](https://clauswilke.com/dataviz/coordinate-systems-axes.html#nonlinear-axes) uses $(1, 3.16, 10, 31.6, 100)$ as an example to illustrate four number lines ([Figure 17](#fig-linear-log-scales)), where $10^{0.5} = \sqrt{10} \approx 3.16$ and $10^{1.5} \approx 31.6$.

<figure id="fig-linear-log-scales" style="max-width:80%"><a href="https://clauswilke.com/dataviz/coordinate-systems-axes.html#fig:linear-log-scales"><img src="https://clauswilke.com/dataviz/coordinate_systems_axes_files/figure-html/linear-log-scales-1.png" alt="Four number lines (Wilke, 2019, p.17)" loading="lazy"></a><figcaption>Figure 17: Four number lines (Wilke, 2019, p.17)</figcaption></figure>

As shown in [Figure 17](#fig-linear-log-scales), the four number lines are interpreted as follows:

- **The first number line** uses a linear scale with tick marks at $(0, 25, 50, 75, 100)$, displaying the original data $x$. The data points are unevenly distributed.
- **The second number line** also uses a linear scale, but applies a logarithm to the data, displaying $\log_{10}(x)$. Data points are evenly distributed, with axis labels showing $\log_{10}(x)$.
- **The third number line** uses the original data $x$ but switches to a logarithmic scale, with tick marks at $(1, 3.16, 10, 31.6, 100)$ (i.e., $(10^{0.0}, 10^{0.5}, 10^{1.0}, 10^{1.5}, 10^{2.0})$). Data points are evenly distributed.
- **The fourth number line** is the same as the third, but the axis label incorrectly reads $\log_{10}(x)$.

Comparing the first and third number lines: for the same data, points that are unevenly distributed on a linear scale become evenly distributed on a logarithmic scale. This adjustment helps observe data that is unevenly distributed, especially data following an exponential growth trend.

Note that switching to a logarithmic scale only changes how the axis tick marks are displayed — it does not change the values of the data points. Therefore, for a chart that only changes the scale without modifying the original data, the axis title must not be written as $\log_{10}(x)$ (see the fourth number line).

**When to use a logarithmic scale and its trade-offs:**

**When to use**

- Data spans an extremely wide range (multiple orders of magnitude), such as population, income, distance, or mass
- Relative change (multiplicative relationships) matters more than absolute differences
- Data follows an exponential growth or decay trend (which appears more linear on a log scale)

**Advantages**

- Compresses data range: allows very large and very small values to be shown together without large values "flattening" the overall structure
- Improves visual distribution: reduces clustering in one interval, making the distribution more uniform
- Highlights multiplicative comparisons: equal axis distances represent equal multiplicative change, better suited for certain analyses
- Helps identify exponential relationships: exponential growth or decay is easier to observe on a log scale

**Disadvantages**

- Not applicable to zero or negative values: the logarithm function is only defined for positive numbers
- Lower readability: not intuitive for readers unfamiliar with logarithmic scales
- May obscure absolute differences: compresses the high-value range, weakening the visual representation of raw differences

For example, [Figure 18](#fig-planets-linear-scale) shows data with a large range that is too concentrated on the left — switching to a logarithmic scale ([Figure 19](#fig-planets-log-scale)) improves the distribution.

```python
planets = sns.load_dataset('planets')
g = sns.scatterplot(data=planets, x='distance', y='mass')
plt.title('Relationship between planetary distance and mass')
plt.show()
```

<figure id="fig-planets-linear-scale" style="max-width:585px"><img src="./index_files/figure-html/fig-planets-linear-scale-output-1.png" alt="Scatter plot: planetary distance vs. mass, linear scale" loading="lazy"><figcaption>Figure 18: Scatter plot: planetary distance vs. mass, linear scale</figcaption></figure>

```python
planets = sns.load_dataset('planets')
g = sns.scatterplot(data=planets, x='distance', y='mass')
g.set_xscale('log')  # default base is 10; use the base parameter to change it
g.set_yscale('log')
plt.show()
```

<figure id="fig-planets-log-scale" style="max-width:599px"><img src="./index_files/figure-html/fig-planets-log-scale-output-1.png" alt="Scatter plot: planetary distance vs. mass, logarithmic scale" loading="lazy"><figcaption>Figure 19: Scatter plot: planetary distance vs. mass, logarithmic scale</figcaption></figure>

> Note: In [Figure 19](#fig-planets-log-scale), the tick marks $(10^0, 10^1, 10^2, ...)$ are evenly spaced on a logarithmic scale. The minor tick marks between each pair of major tick marks represent linearly spaced actual values — for example, between $10^0$ and $10^1$ they are $2, 3, ..., 9$, and between $10^1$ and $10^2$ they are $20, 30, ..., 90$, and so on.

Because a logarithmic scale has no zero (with 1, i.e., the base raised to the power of 0, as the origin), **a logarithmic scale is well suited for displaying ratio data**. For example, [Wilke (2019, pp.18-20)](https://clauswilke.com/dataviz/coordinate-systems-axes.html#fig:texas-counties-pop-ratio-log) divides each county's population in Texas by the median population as the y-axis, using a logarithmic scale ([Figure 20](#fig-texas-counties-pop-ratio-log)) to show how each county's population is distributed around the median (a ratio of 1 means the county's population equals exactly the median).

<figure id="fig-texas-counties-pop-ratio-log"><a href="https://clauswilke.com/dataviz/coordinate-systems-axes.html#fig:texas-counties-pop-ratio-log"><img src="https://clauswilke.com/dataviz/coordinate_systems_axes_files/figure-html/texas-counties-pop-ratio-log-1.png" alt="Texas county population distribution — logarithmic scale" loading="lazy"></a><figcaption>Figure 20: Texas county population distribution — logarithmic scale</figcaption></figure>

If the data in [Figure 20](#fig-texas-counties-pop-ratio-log) were displayed with a linear scale, the origin would be 0, making it impossible to clearly show the distribution of values around 1 ([Figure 21](#fig-texas-counties-pop-ratio-lin)).

<figure id="fig-texas-counties-pop-ratio-lin"><a href="https://clauswilke.com/dataviz/coordinate-systems-axes.html#fig:texas-counties-pop-ratio-lin"><img src="https://clauswilke.com/dataviz/coordinate_systems_axes_files/figure-html/texas-counties-pop-ratio-lin-1.png" alt="Texas county population distribution — linear scale" loading="lazy"></a><figcaption>Figure 21: Texas county population distribution — linear scale</figcaption></figure>

### Regression Plot {#regression-plot}

**A regression plot** fits the scatter plot to a line, showing the relationship between two variables. The most common is **linear fitting**, which fits a linear regression line to the scatter plot. The confidence interval shows the uncertainty of the regression line (as an estimate): at a 95% confidence level, the true value has a 95% chance of falling within that interval. In [Figure 22](#fig-regression-plot), the line is the linear regression line and the shaded area is the confidence interval.

```python
sns.lmplot(data=df, x='bill_length_mm', y='bill_depth_mm', hue='sex')
plt.show()
```

<figure id="fig-regression-plot" style="max-width:561px"><img src="./index_files/figure-html/fig-regression-plot-output-1.png" alt="Linear regression plot" loading="lazy"><figcaption>Figure 22: Linear regression plot</figcaption></figure>

`sns.lmplot()` (linear model plot) uses a 95% confidence interval by default to measure the uncertainty of the regression line.

> Note: The `hue` parameter only works with discrete data.

## Line Plot {#sec-line-plot}

In a **scatter plot**, data points exist independently and are typically used to explore the correlation or distribution between **two variables**, with no inherent ordering among data points. In a **line plot**, data points are connected by line segments to emphasize continuity or trend, typically used for time-series data to show how **one variable** changes over time, where data points have an inherent ordering.

For example, [Figure 23](#fig-lineplot-hue) shows how monthly passenger counts for an airline change over the years:

```python
sns.lineplot(
    data=flights, x='year', y='passengers',
    hue='month',
)
# note: year and passengers are not strictly continuous, but the data is sufficient to show trends
plt.show()
```

<figure id="fig-lineplot-hue" style="max-width:593px"><img src="./index_files/figure-html/fig-lineplot-hue-output-1.png" alt="Line plot with colors distinguishing months" loading="lazy"><figcaption>Figure 23: Line plot with colors distinguishing months</figcaption></figure>

You can also display markers by setting `markers=True` and `dashes=False` ([Figure 24](#fig-lineplot-hue-style)):

```python
sns.lineplot(
    data=flights, x='year', y='passengers',
    hue='month', style='month',
    markers=True,  # must be used together with style
    dashes=False,
)
plt.show()
```

<figure id="fig-lineplot-hue-style" style="max-width:593px"><img src="./index_files/figure-html/fig-lineplot-hue-style-output-1.png" alt="Line plot with colors and marker shapes distinguishing months" loading="lazy"><figcaption>Figure 24: Line plot with colors and marker shapes distinguishing months</figcaption></figure>

When there are many data points, it is not recommended to display markers in a line plot — too many markers impede readability; clean lines better convey the trend [(Wilke, 2019, pp. 135-137)](https://clauswilke.com/dataviz/time-series.html#multiple-time-series-and-doseresponse-curves).

A similar effect can be achieved with a point plot (see [Figure 25](#fig-pointplot-passenger-trend)), but `sns.pointplot()` cannot use different marker shapes to distinguish variables and cannot remove markers, so `sns.lineplot()` is the better choice for observing trends over time.

```python
sns.pointplot(
    data=flights, x='year', y='passengers', hue='month',
)
plt.show()
```

<figure id="fig-pointplot-passenger-trend" style="max-width:593px"><img src="./index_files/figure-html/fig-pointplot-passenger-trend-output-1.png" alt="Point plot: passenger count trend over time" loading="lazy"><figcaption>Figure 25: Point plot: passenger count trend over time</figcaption></figure>

When the y-axis variable has multiple values at each time point and no color distinction is applied, `sns.lineplot()` automatically generates a mean line and error band (default 95% confidence level), see [Figure 26](#fig-lineplot-without-hue-style):

```python
sns.lineplot(data=flights, x='year', y='passengers')
plt.show()
```

<figure id="fig-lineplot-without-hue-style" style="max-width:593px"><img src="./index_files/figure-html/fig-lineplot-without-hue-style-output-1.png" alt="Without hue, a mean line is generated (upper/lower edges indicate peak and off-peak seasons)" loading="lazy"><figcaption>Figure 26: Without hue, a mean line is generated (upper/lower edges indicate peak and off-peak seasons)</figcaption></figure>

**When using color to distinguish lines in a line plot, note:**

- **The order of colors in the legend should match the order of the lines.**
- **Choose colors that are accessible to color-vision-impaired readers.**

In [Figure 27](#fig-tech-stocks-bad-legend), the legend and line color orders are inconsistent, which increases reading difficulty. [Wilke (2019, p.248)](https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-bad-legend) provides a counter-example:

<figure id="fig-tech-stocks-bad-legend" style="max-width:85%"><a href="https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-bad-legend"><img src="https://clauswilke.com/dataviz/redundant_coding_files/figure-html/tech-stocks-bad-legend-1.png" alt="Counter-example: legend and line color order do not match" loading="lazy"></a><figcaption>Figure 27: Counter-example: legend and line color order do not match</figcaption></figure>

In contrast, [Figure 28](#fig-tech-stocks-good-legend) has matching legend and line color orders. [Wilke (2019, p.249)](https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-good-legend) provides the improved chart:

<figure id="fig-tech-stocks-good-legend" style="max-width:85%"><a href="https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-good-legend"><img src="https://clauswilke.com/dataviz/redundant_coding_files/figure-html/tech-stocks-good-legend-1.png" alt="Improved version: legend and line color order match (and colors are accessible to color-vision-impaired readers)" loading="lazy"></a><figcaption>Figure 28: Improved version: legend and line color order match (and colors are accessible to color-vision-impaired readers)</figcaption></figure>

[Wilke (2019, p.250)](https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-good-legend-cvd) also shows how [Figure 28](#fig-tech-stocks-good-legend) appears under simulations of different color vision deficiencies and after desaturation ([Figure 29](#fig-tech-stocks-good-legend-cvd)):

<figure id="fig-tech-stocks-good-legend-cvd"><a href="https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-good-legend-cvd"><img src="https://clauswilke.com/dataviz/redundant_coding_files/figure-html/tech-stocks-good-legend-cvd-1.png" alt="Color vision deficiency simulations &amp; desaturation (deuteranopia, protanopia, tritanopia, and desaturated)" loading="lazy"></a><figcaption>Figure 29: Color vision deficiency simulations &amp; desaturation (deuteranopia, protanopia, tritanopia, and desaturated)</figcaption></figure>

From [Figure 29](#fig-tech-stocks-good-legend-cvd), the color scheme in [Figure 28](#fig-tech-stocks-good-legend) is distinguishable for all three types of color vision deficiencies, and remains distinguishable by lightness after desaturation. This is why matching legend and line color order is especially important.

Additionally, [Wilke (2019, p.251)](https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-good-no-legend) recommends **removing the legend and labeling each line directly** ([Figure 30](#fig-tech-stocks-good-no-legend)), which saves readers the effort of consulting a legend and makes the chart easier to read. However, this is difficult to implement in Seaborn, so in this course it is sufficient to use a legend with colors in the correct order as in [Figure 28](#fig-tech-stocks-good-legend).

<figure id="fig-tech-stocks-good-no-legend" style="max-width:90%"><a href="https://clauswilke.com/dataviz/redundant-coding.html#fig:tech-stocks-good-no-legend"><img src="https://clauswilke.com/dataviz/redundant_coding_files/figure-html/tech-stocks-good-no-legend-1.png" alt="Remove legend and label lines directly" loading="lazy"></a><figcaption>Figure 30: Remove legend and label lines directly</figcaption></figure>

## Heatmap {#heatmap}

### Pivot Table {#pivot-table}

Before creating a heatmap, the original data must first be reshaped into a **pivot table**. A pivot table presents two variables from the original table in matrix form: column names represent one variable and row names represent the other.

The pivot operation converts all unique values in a column of the original table into new column labels or row indices. For example, [Table 3](#tbl-flights-pivot) converts all unique values of the `'year'` column in [Table 2](#tbl-flights-head) (1949–1960) into new column names, and the unique values of the `'month'` column into row names.

The pivot and melt operations are opposites: pivot converts a "long" table into a "wide" table, while melt converts a "wide" table into a "long" table (melt turns column names into data values, increasing the number of rows).

```python
flights.head()
```

<p class="tblcap" id="tbl-flights-head">Table 2: Original flights dataset (first five rows)</p>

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
      <th>year</th>
      <th>month</th>
      <th>passengers</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1949</td>
      <td>Jan</td>
      <td>112</td>
    </tr>
    <tr>
      <th>1</th>
      <td>1949</td>
      <td>Feb</td>
      <td>118</td>
    </tr>
    <tr>
      <th>2</th>
      <td>1949</td>
      <td>Mar</td>
      <td>132</td>
    </tr>
    <tr>
      <th>3</th>
      <td>1949</td>
      <td>Apr</td>
      <td>129</td>
    </tr>
    <tr>
      <th>4</th>
      <td>1949</td>
      <td>May</td>
      <td>121</td>
    </tr>
  </tbody>
</table>
</div></div>

```python
# create pivot table (can also be named matrix)
flights_pivot = pd.pivot_table(
    flights,
    index='month',   # unique values of 'month' become row index
    columns='year',  # unique values of 'year' become column names
    values='passengers',
    observed=False,  # show all possible combinations of categorical variables
)

flights_pivot
```

<p class="tblcap" id="tbl-flights-pivot">Table 3: Pivot table: year &amp; month vs. passenger count</p>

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
      <th>year</th>
      <th>1949</th>
      <th>1950</th>
      <th>1951</th>
      <th>1952</th>
      <th>1953</th>
      <th>1954</th>
      <th>1955</th>
      <th>1956</th>
      <th>1957</th>
      <th>1958</th>
      <th>1959</th>
      <th>1960</th>
    </tr>
    <tr>
      <th>month</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Jan</th>
      <td>112.0</td>
      <td>115.0</td>
      <td>145.0</td>
      <td>171.0</td>
      <td>196.0</td>
      <td>204.0</td>
      <td>242.0</td>
      <td>284.0</td>
      <td>315.0</td>
      <td>340.0</td>
      <td>360.0</td>
      <td>417.0</td>
    </tr>
    <tr>
      <th>Feb</th>
      <td>118.0</td>
      <td>126.0</td>
      <td>150.0</td>
      <td>180.0</td>
      <td>196.0</td>
      <td>188.0</td>
      <td>233.0</td>
      <td>277.0</td>
      <td>301.0</td>
      <td>318.0</td>
      <td>342.0</td>
      <td>391.0</td>
    </tr>
    <tr>
      <th>Mar</th>
      <td>132.0</td>
      <td>141.0</td>
      <td>178.0</td>
      <td>193.0</td>
      <td>236.0</td>
      <td>235.0</td>
      <td>267.0</td>
      <td>317.0</td>
      <td>356.0</td>
      <td>362.0</td>
      <td>406.0</td>
      <td>419.0</td>
    </tr>
    <tr>
      <th>Apr</th>
      <td>129.0</td>
      <td>135.0</td>
      <td>163.0</td>
      <td>181.0</td>
      <td>235.0</td>
      <td>227.0</td>
      <td>269.0</td>
      <td>313.0</td>
      <td>348.0</td>
      <td>348.0</td>
      <td>396.0</td>
      <td>461.0</td>
    </tr>
    <tr>
      <th>May</th>
      <td>121.0</td>
      <td>125.0</td>
      <td>172.0</td>
      <td>183.0</td>
      <td>229.0</td>
      <td>234.0</td>
      <td>270.0</td>
      <td>318.0</td>
      <td>355.0</td>
      <td>363.0</td>
      <td>420.0</td>
      <td>472.0</td>
    </tr>
    <tr>
      <th>Jun</th>
      <td>135.0</td>
      <td>149.0</td>
      <td>178.0</td>
      <td>218.0</td>
      <td>243.0</td>
      <td>264.0</td>
      <td>315.0</td>
      <td>374.0</td>
      <td>422.0</td>
      <td>435.0</td>
      <td>472.0</td>
      <td>535.0</td>
    </tr>
    <tr>
      <th>Jul</th>
      <td>148.0</td>
      <td>170.0</td>
      <td>199.0</td>
      <td>230.0</td>
      <td>264.0</td>
      <td>302.0</td>
      <td>364.0</td>
      <td>413.0</td>
      <td>465.0</td>
      <td>491.0</td>
      <td>548.0</td>
      <td>622.0</td>
    </tr>
    <tr>
      <th>Aug</th>
      <td>148.0</td>
      <td>170.0</td>
      <td>199.0</td>
      <td>242.0</td>
      <td>272.0</td>
      <td>293.0</td>
      <td>347.0</td>
      <td>405.0</td>
      <td>467.0</td>
      <td>505.0</td>
      <td>559.0</td>
      <td>606.0</td>
    </tr>
    <tr>
      <th>Sep</th>
      <td>136.0</td>
      <td>158.0</td>
      <td>184.0</td>
      <td>209.0</td>
      <td>237.0</td>
      <td>259.0</td>
      <td>312.0</td>
      <td>355.0</td>
      <td>404.0</td>
      <td>404.0</td>
      <td>463.0</td>
      <td>508.0</td>
    </tr>
    <tr>
      <th>Oct</th>
      <td>119.0</td>
      <td>133.0</td>
      <td>162.0</td>
      <td>191.0</td>
      <td>211.0</td>
      <td>229.0</td>
      <td>274.0</td>
      <td>306.0</td>
      <td>347.0</td>
      <td>359.0</td>
      <td>407.0</td>
      <td>461.0</td>
    </tr>
    <tr>
      <th>Nov</th>
      <td>104.0</td>
      <td>114.0</td>
      <td>146.0</td>
      <td>172.0</td>
      <td>180.0</td>
      <td>203.0</td>
      <td>237.0</td>
      <td>271.0</td>
      <td>305.0</td>
      <td>310.0</td>
      <td>362.0</td>
      <td>390.0</td>
    </tr>
    <tr>
      <th>Dec</th>
      <td>118.0</td>
      <td>140.0</td>
      <td>166.0</td>
      <td>194.0</td>
      <td>201.0</td>
      <td>229.0</td>
      <td>278.0</td>
      <td>306.0</td>
      <td>336.0</td>
      <td>337.0</td>
      <td>405.0</td>
      <td>432.0</td>
    </tr>
  </tbody>
</table>
</div></div>

**About the `aggfunc` parameter.** The `aggfunc` (aggregation function) in `pd.pivot_table()` defaults to `'mean'`, meaning when a single cell corresponds to multiple rows in the original data, it takes the mean by default.

In [Table 2](#tbl-flights-head), each combination of year and month has only one passenger value, so no averaging is needed. However, in the penguin dataset shown in [Table 4](#tbl-penguins-head), there is more than one penguin per species-island combination, and each combination maps to a single cell in the pivot table ([Table 5](#tbl-penguins-pivot)), so the default mean is applied.

```python
df.head()
```

<p class="tblcap" id="tbl-penguins-head">Table 4</p>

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
      <th>species</th>
      <th>island</th>
      <th>bill_length_mm</th>
      <th>bill_depth_mm</th>
      <th>flipper_length_mm</th>
      <th>body_mass_g</th>
      <th>sex</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Adelie</td>
      <td>Torgersen</td>
      <td>39.1</td>
      <td>18.7</td>
      <td>181.0</td>
      <td>3750.0</td>
      <td>Male</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Adelie</td>
      <td>Torgersen</td>
      <td>39.5</td>
      <td>17.4</td>
      <td>186.0</td>
      <td>3800.0</td>
      <td>Female</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Adelie</td>
      <td>Torgersen</td>
      <td>40.3</td>
      <td>18.0</td>
      <td>195.0</td>
      <td>3250.0</td>
      <td>Female</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Adelie</td>
      <td>Torgersen</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Adelie</td>
      <td>Torgersen</td>
      <td>36.7</td>
      <td>19.3</td>
      <td>193.0</td>
      <td>3450.0</td>
      <td>Female</td>
    </tr>
  </tbody>
</table>
</div></div>

```python
# create pivot table using species and island columns from the penguin dataset
df_pivot = pd.pivot_table(
    df,
    index='species',
    columns='island',
    values='bill_length_mm',
)

df_pivot
```

<p class="tblcap" id="tbl-penguins-pivot">Table 5: Pivot table: penguin species &amp; island vs. bill length</p>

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
      <th>island</th>
      <th>Biscoe</th>
      <th>Dream</th>
      <th>Torgersen</th>
    </tr>
    <tr>
      <th>species</th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Adelie</th>
      <td>38.975000</td>
      <td>38.501786</td>
      <td>38.95098</td>
    </tr>
    <tr>
      <th>Chinstrap</th>
      <td>NaN</td>
      <td>48.833824</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>Gentoo</th>
      <td>47.504878</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>
</div></div>

### Creating a Heatmap {#creating-a-heatmap}

Using [Table 3](#tbl-flights-pivot) to create a heatmap, see [Figure 31](#fig-heatmap-flights):

```python
sns.heatmap(
    data=flights_pivot,
    cbar_kws={'label': 'passengers'},  # colorbar label
)
plt.show()
```

<figure id="fig-heatmap-flights" style="max-width:574px"><img src="./index_files/figure-html/fig-heatmap-flights-output-1.png" alt="Basic heatmap: flights" loading="lazy"><figcaption>Figure 31: Basic heatmap: flights</figcaption></figure>

`.heatmap` plots directly from a matrix-shaped table, rather than specifying particular columns through x/y parameters. `cbar_kws` (colorbar keyword arguments) sets the label for the colorbar.

Additional parameters such as `cmap` and `annot` can be used to further customize the heatmap ([Figure 32](#fig-heatmap-flights-arguments)):

```python
sns.heatmap(
    data=flights_pivot,
    cbar_kws={'label': 'passengers'},
    cmap='viridis',  # Matplotlib built-in colormap
    annot=True,      # show values in each cell
    fmt='.0f',       # format: integer ('.nf' keeps n decimal places)
)
plt.show()
```

<figure id="fig-heatmap-flights-arguments" style="max-width:574px"><img src="./index_files/figure-html/fig-heatmap-flights-arguments-output-1.png" alt="Heatmap with additional parameters" loading="lazy"><figcaption>Figure 32: Heatmap with additional parameters</figcaption></figure>

`cmap` accepts the name of a predefined color palette or colormap from Seaborn or Matplotlib, such as `'crest'`, `'flare'`, `'viridis'`, or `'pink'`.

Similarly, using [Table 5](#tbl-penguins-pivot) to create a heatmap ([Figure 33](#fig-heatmap-penguins)):

```python
sns.heatmap(
    data=df_pivot,
    cmap='crest',
    cbar_kws={'label': 'bill_length_mm'},
    annot=True,
)
plt.show()
```

<figure id="fig-heatmap-penguins" style="max-width:566px"><img src="./index_files/figure-html/fig-heatmap-penguins-output-1.png" alt="Penguin data heatmap" loading="lazy"><figcaption>Figure 33: Penguin data heatmap</figcaption></figure>

## 2D Histogram {#d-histogram}

According to [Wilke (2019, pp. 222-225)](https://clauswilke.com/dataviz/overlapping-points.html#fig:nycflights-points), scatter plots with semi-transparent points can show the distribution of data across two variables, but when data points are too numerous and dense, a scatter plot struggles to convey the overall distribution (see [Figure 34](#fig-nycflights-points): high-density areas appear as uniform dark blotches while low-density areas are nearly invisible).

<figure id="fig-nycflights-points" style="max-width:80%"><a href="https://clauswilke.com/dataviz/overlapping-points.html#fig:nycflights-points"><img src="https://clauswilke.com/dataviz/overlapping_points_files/figure-html/nycflights-points-1.png" alt="Scatter plot with too many dense data points (Wilke, 2019, p. 223)" loading="lazy"></a><figcaption>Figure 34: Scatter plot with too many dense data points (Wilke, 2019, p. 223)</figcaption></figure>

In such cases, a **2D histogram** can be used instead: the x-y plane is divided into small rectangles (bins), the number of data points falling into each bin is counted, and each rectangle is colored according to that count (see [Figure 35](#fig-2d-histogram)):

```python
sns.histplot(
    data=df, x='bill_depth_mm', y='bill_length_mm',
    cbar=True,  # show colorbar
    cbar_kws={'label': 'count'},
)
plt.show()
```

<figure id="fig-2d-histogram" style="max-width:570px"><img src="./index_files/figure-html/fig-2d-histogram-output-1.png" alt="2D histogram" loading="lazy"><figcaption>Figure 35: 2D histogram</figcaption></figure>

[Table 6](#tbl-heatmap-2d-histogram) shows the differences between heatmaps and 2D histograms:

<p class="tblcap" id="tbl-heatmap-2d-histogram">Table 6: Differences between heatmaps and 2D histograms</p>

| Property | Heatmap | 2D Histogram |
|------|------|------|
| Input data | Pre-processed matrix (usually from a pivot table) | Raw data |
| Axes | Usually represent two discrete variables | Usually represent two continuous variables |
| Number of variables | Three: axes and color | Two: axes only |
| Color meaning | Magnitude of the value in each cell | Number of data points in each bin |
| Layout | Fixed rows and columns, fixed color-value mapping | Shape can vary depending on the number of bins |
| Main use | Show numerical patterns in a matrix | Show the joint distribution density of two variables |

## Joint Plot {#joint-plot}

`sns.jointplot()` can simultaneously display the bivariate distribution of two variables along with their individual univariate distributions.

As shown in [Figure 36](#fig-jointplot-histograms), you can display a 2D histogram (same as [Figure 35](#fig-2d-histogram)) while also showing the 1D histogram of each variable:

```python
sns.jointplot(
    data=df, x='bill_depth_mm', y='bill_length_mm',
    kind='hist',  # default is 'scatter'; changed here to histogram
)
plt.show()
```

<figure id="fig-jointplot-histograms" style="max-width:561px"><img src="./index_files/figure-html/fig-jointplot-histograms-output-1.png" alt="Joint plot: histogram form" loading="lazy"><figcaption>Figure 36: Joint plot: histogram form</figcaption></figure>

You can also set `kind='hex'` to use hexagonal bins in the center panel ([Figure 37](#fig-jointplot-hexagonal)):

```python
sns.jointplot(
    data=df, x='bill_depth_mm', y='bill_length_mm',
    kind='hex',
)
plt.show()
```

<figure id="fig-jointplot-hexagonal" style="max-width:561px"><img src="./index_files/figure-html/fig-jointplot-hexagonal-output-1.png" alt="Joint plot: hexagonal bin form" loading="lazy"><figcaption>Figure 37: Joint plot: hexagonal bin form</figcaption></figure>

Color can also be used to distinguish variables ([Figure 38](#fig-jointplot-hue)):

```python
sns.jointplot(
    data=df, x="bill_depth_mm", y="bill_length_mm",
    hue="species",
)
plt.show()
```

<figure id="fig-jointplot-hue" style="max-width:561px"><img src="./index_files/figure-html/fig-jointplot-hue-output-1.png" alt="Joint plot: using hue (marginal plots automatically become density plots)" loading="lazy"><figcaption>Figure 38: Joint plot: using hue (marginal plots automatically become density plots)</figcaption></figure>

You can also use `kind='kde'` (kernel density estimation) to generate smoothed distribution curves (see [Figure 39](#fig-jointplot-kde)). However, smoothed curves are not actual data and can mislead readers, especially when there are few data points, so they are not recommended in this course.

```python
sns.jointplot(
    data=df, x="bill_depth_mm", y="bill_length_mm",
    hue="species", kind='kde',
)
plt.show()
```

<figure id="fig-jointplot-kde" style="max-width:561px"><img src="./index_files/figure-html/fig-jointplot-kde-output-1.png" alt="Joint plot: KDE smoothing (not recommended)" loading="lazy"><figcaption>Figure 39: Joint plot: KDE smoothing (not recommended)</figcaption></figure>

## Pair Plot {#pair-plot}

`sns.pairplot()` makes it easy to plot pairwise distributions for multiple variables (i.e., multiple columns) in the original dataset, forming a grid of plots ([Figure 40](#fig-pairplot)):

```python
sns.pairplot(data=df, hue='species', height=1.7)
plt.show()
```

<figure id="fig-pairplot" style="max-width:762px"><img src="./index_files/figure-html/fig-pairplot-output-1.png" alt="Pair plot (height adjusts the figure height)" loading="lazy"><figcaption>Figure 40: Pair plot (height adjusts the figure height)</figcaption></figure>

In [Figure 40](#fig-pairplot), the four ratio variables in the original DataFrame are automatically detected and plotted: the diagonal plots are the univariate distributions of each variable, while the remaining subplots are bivariate distributions based on each pair of variables.

You can also modify the format of the diagonal and off-diagonal plots using `diag_kind` and `kind` ([Figure 41](#fig-pairplot-histograms)):

```python
sns.pairplot(
    data=df,
    hue='species',
    diag_kind='hist',  # format of diagonal plots
    kind='hist',       # format of off-diagonal bivariate plots
    height=1.7,
)
plt.show()
```

<figure id="fig-pairplot-histograms" style="max-width:762px"><img src="./index_files/figure-html/fig-pairplot-histograms-output-1.png" alt="Pair plot: histogram form" loading="lazy"><figcaption>Figure 41: Pair plot: histogram form</figcaption></figure>
