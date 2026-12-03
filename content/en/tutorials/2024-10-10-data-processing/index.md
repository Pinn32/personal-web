---
title: Data Processing
date: '2024-10-10'
description: 'Data processing/cleaning workflows in Pandas: missing values, duplicates,
  reshaping, joins, aggregations, pivoting, etc.'
tags:
- Python
- Pandas
- DataFrame
aliases:
- /tutorials/data-processing/
---

<details class="fold"><summary>Environment &amp; Versions</summary>

```python
python==3.12
pandas==2.2.2
```

</details>

## Handling Missing Values {#handling-missing-values}

**Reading CSV Files:**  

- Use `pd.read_csv(path)` to load a CSV file into a Pandas DataFrame.  
- Ensure path separators use forward slashes `/` (or escaped backslashes `\\` for Win).

```python
# import data
import pandas as pd
path = "../../../src/data/beer-and-curry.csv"
df = pd.read_csv(path) # read csv file into a DataFrame
df.head(2) # view first 2 rows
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

### Dropping Missing Values {#dropping-missing-values}

Use `dropna()` to remove rows with missing values in the columns required for analysis.

```python
# drop rows where 'text' or 'retweet_count' is missing (value is NA or NaN)
df_clean = df.dropna(subset=["text", "retweet_count"])
```

**Dropping Missing Values:**  

- Use `df.dropna()` to remove rows containing missing values (NA or NaN).  
- By default, it removes any row with at least one missing value.  
- Specify `subset` as a list of column names to only consider missing values in those columns for removal.  
- Use parentheses `()` or square brackets `[]` for the subset list.  

> **Note:** For data preprocessing, selectively drop rows with missing values only in columns relevant to your analysis to maintain data accuracy.  

```python
df.shape # view original shape (num of rows, num of cols)
```

````out
(430, 14)
````

```python
df_clean.shape # shape after dropping rows with missing values
```

````out
(429, 14)
````

### Filling Missing Values {#filling-missing-values}

Use `fillna()` when a missing value should be replaced rather than removed.

```python
# fill missing values in 'mentions' with a placeholder string
df["mentions"] = df["mentions"].fillna("No Mentioned User")

# view replaced values in 'mentions' column
df.head(3)["mentions"]
```

````out
0                                    No Mentioned User
1    @lizzie_hubbard2 @JetsettersFlyin @suziday123 ...
2    @craftbeerncl! @RidgesideBrewer @Manjitskitche...
Name: mentions, dtype: object
````

**Filling Missing Values:**  

- Use `df.fillna(value)` to replace missing values in a specific column with a placeholder, such as a string.  
- Assign the result back to the column to update the DataFrame.  

### Replacing Specific Values {#replacing-specific-values}

Use `replace()` to convert placeholder values into a more useful representation.

```python
# replace the placeholder string with 0
df["mentions"] = df["mentions"].replace("No Mentioned User", 0)

# view replaced values in 'mentions' column
df.head(3)["mentions"]
```

````out
0                                                    0
1    @lizzie_hubbard2 @JetsettersFlyin @suziday123 ...
2    @craftbeerncl! @RidgesideBrewer @Manjitskitche...
Name: mentions, dtype: object
````

**Replacing Specific Values:**  

- Use `df.replace(old_value, new_value)` to substitute specific values in a column.  
- This is useful for converting placeholders into more appropriate representations, like numbers.  

## Renaming and Creating Columns {#renaming-and-creating-columns}

### Renaming Columns {#renaming-columns}

Use `rename()` to make column names shorter and more descriptive.

```python
# rename 'text' to 'content' and 'created_at' to 'date'
df = df.rename(columns={"text": "content", "created_at": "date"})

# view renamed columns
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

**Renaming Columns:**  

- Use `df.rename(columns={'old_name': 'new_name'})` to rename columns using a dictionary.  
- This improves readability and descriptiveness.  
- Similarly, use `index` parameter for renaming indices.  

### Creating New Columns {#creating-new-columns}

Drop rows with missing follower counts before creating derived metrics.

```python
# specify specific column(s) to drop rows with missing values
df = df.dropna(subset=["user.followers_count"])

# view cleaned data with no missing follower counts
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

**Creating New Columns:**  

- First, clean the data by dropping rows with missing values in relevant columns using `df.dropna(subset=['column'])`.  

#### Applying Basic Column Operations {#applying-basic-column-operations}

Create a new column by applying a vectorized calculation to an existing column.

```python
# create a new column 'followers_k' by dividing 'user.followers_count' by 1000
df["followers_k"] = df["user.followers_count"] / 1000

# view the new column alongside the original follower count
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

**Creating New Columns:**  

- Create new columns by performing vectorized operations on existing columns, e.g., `df['new_col'] = df['existing_col'] / 1000`.  

#### Applying a Custom Function {#applying-a-custom-function}

Define a reusable function when the transformation is clearer as named logic.

```python
# define a function to calculate engagement rate (ER) as a percentage
def calc_er(engagement_count, follower_count):
    return (engagement_count / follower_count) * 100
```

```python
# apply and assign the calculated engagement rate to a new column 'er_rt_fo'
df["er_rt_fo"] = calc_er(
    df["retweet_count"],
    df["user.followers_count"],
)

# view the new engagement rate column alongside the original metrics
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
# visualize the relationship between engagement rate & two other metrics
ax = df[["er_rt_fo", "retweet_count", "user.followers_count"]].plot(
    subplots=True,
    title="Engagement Rate vs Retweets and Followers",
)
```

<figure style="max-width:592px"><img src="./index_files/figure-html/cell-14-output-1.png" alt="" loading="lazy"></figure>

**Creating New Columns:**  

- Define a function for complex calculations, such as efficiency ratio: ER = (effective cost / full cost) *  100.  
- Apply the function to DataFrame columns to generate new metrics.  
- Use `.values` if needed to extract array from Series.  
- Visualize relationships using `df.plot()` with `subplots=True` for separate plots, `figsize` for dimensions, and `kind` for plot types (default 'line', options include 'bar', 'hist', 'scatter', 'pie').  

## Finding Duplicates {#finding-duplicates}

Remove fully duplicated rows with `duplicated()`.

```python
# drop fully duplicated rows (keep the first occurrence)
# ~ is the negation operator
df = df[~df.duplicated()]
```

**Finding Duplicates:**  

- Use `df.duplicated()` to identify duplicate rows; it returns a boolean Series.  
- Use `~df.duplicated()` to keep only unique rows.  
- Specify `subset` as a list of columns to check for duplicates based on those columns only.  
- Use `keep=False` to mark all duplicates.  

Find users who posted multiple times on the same date by specifying a subset of columns.

```python
# find duplicated rows based on 'user' and 'date' columns (keep all occurrences)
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

## Reordering and Reshaping Data {#reordering-and-reshaping-data}

Sort rows by multiple columns with `sort_values()`.

```python
# sort by 'retweet_count' and then by 'user.followers_count' descending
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

**Reordering and Reshaping:**  

- Use `df.sort_values(by=['col1', 'col2'], ascending=False)` to sort rows by multiple columns in descending order.  
- Use `df.transpose()` to swap rows and columns.  

Transpose the DataFrame when you need to switch rows and columns for inspection.

```python
df.transpose().head(3) # view the DataFrame with rows and columns swapped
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

## Joining Data {#joining-data}

Load a second dataset and combine it with `concat()`.

```python
path2 = "../../../src/data/keto-and-vegan.csv"
df2 = pd.read_csv(path2, encoding="latin-1") # load df
df2.head(2) # view first 2 rows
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

Append matching tables vertically:

```python
# concatenate df and df2 vertically (stack rows)
pd.concat([df, df2]).iloc[428:432,] # view row 428 to 431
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

**Joining Data:**  

- Load additional datasets with `pd.read_csv()` and specify `encoding` if necessary.  
- Use `pd.concat([df1, df2])` to vertically concatenate DataFrames with matching columns.  
- Reset the index with `.reset_index(drop=True)` to create a continuous index.  

Reset the index after concatenation when you want a continuous row index.

```python
# concatenate df and df2, then reset the index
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

## Grouping and Aggregation {#grouping-and-aggregation}

Use `groupby()` with `agg()` to compute summary statistics by group. The example below calculates total retweets and average follower count for each user.

```python
# group by 'user', then aggregate 'retweet_count' with sum 
# and 'user.followers_count' with mean
df_agg = df.groupby("user").agg(
    {"retweet_count": "sum", "user.followers_count": "mean",}
)

# view the aggregated result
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

**Grouping and Aggregation:**  

- Use `df.groupby('column').agg({'col1': 'sum', 'col2': 'mean'})` to group by a column and compute aggregate statistics.  
- Verify the number of groups using `df[~df.duplicated(subset='column')].shape` or `df['column'].nunique()`.  

You can compare the grouped result with the number of unique users:

```python
# count unique users by dropping duplicates based on 'user' column
df[~df.duplicated(subset="user")].shape
```

````out
(390, 16)
````

```python
# or simply count the number of unique users with nunique()
df["user"].nunique()
```

````out
390
````

## Melting and Pivoting {#melting-and-pivoting}

### Melting Data {#melting-data}

**Melting: wide → long**  

Use `melt()` to convert wide data into long format for analysis and plotting.

```python
# create a sample wide-format DataFrame with pet types and counts
df_wide = pd.DataFrame(
    data=[
        ["cat", 4, 5],
        ["dog", 7, 4],
        ["rabbit", 2, 3],
    ],
    columns=["pet", "male", "female"],
)

df_wide # view it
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

Without arguments, `melt()` collapses all columns into variable-value pairs.

```python
df_wide.melt() # melt all cols into variable-value pairs (pivot longer)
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

Specify identifier and value columns for a structured long-format result.

```python
melted_df = pd.melt(
    df_wide,
    id_vars=["pet"], # keep 'pet' as identifier column
    value_vars=["male", "female"], # value columns
    var_name="sex", # name for the new variable column
    value_name="count", # name for the new value column
)
```

### Pivoting Data {#pivoting-data}

**Pivot: long → wide**  

Pivot the long data back to wide format:

```python
df_pivot = melted_df.pivot(
    index="pet", # identifier column becomes index
    columns="sex", # categories in variable column becomes new columns
    values="count", # value column becomes new values
).reset_index() # reset index to turn 'pet' back into a column

df_pivot.columns.name = None # remove the name of the columns index

df_pivot # view the pivoted DataFrame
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

Use `pivot_table()` instead of `pivot()` when there are duplicate index/column combinations, and specify an aggregation function like `aggfunc='mean'` to summarize duplicates.

For example, if we have duplicate pet entries:

```python
# create a sample DataFrame with duplicate pet entries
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
df_long # view the long-format DataFrame with duplicates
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

To pivot this long data back to wide format, we can use `pivot_table()` to handle duplicates:

```python
# create a pivot table that averages counts for duplicate entries
(df_long
.pivot_table(
    index="pet",
    columns="sex",
    values="count",
    aggfunc="mean", # average counts for duplicate entries
)
.rename_axis(None, axis=1) # remove the name of the columns headers
.rename_axis(None) # remove the name of the index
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
