---
title: Twitter Sentiment Analysis of Catalan Referendum
date: '2024-11-01'
description: Sentiment mining on tweets surrounding the 2017 Catalan independence
  referendum using NLP techniques.
tags:
- Python
- NLP
- Social Media
cover: cover.png
aliases:
- /projects/catalan-referendum/
---

<details class="fold"><summary>Environment &amp; Versions</summary>

```python
python==3.12
pandas==2.2.2
matplotlib==3.9.x
seaborn==0.13.2
```

</details>

## Introduction {#introduction}

This project uses a data set consisting of tweets about the Catalan referendum in Spain on Twitter, with attributes including basic information and emotional word counts of each tweet detected by different lexicons (Jiménez-Zafra et al., 2021) (see [Appendix I](#appendix-attributes) for further description of attributes). A bar plot addresses performance differences between lexicons in detecting sentiment among tweets. In addition, the distribution of the author’s popularity among all tweets is illustrated by a histogram, distinguished by sentiments.

<details class="fold"><summary>Code</summary>

```python
# Import libraries
import pandas as pd   # data manipulation
import matplotlib.pyplot as plt   # plotting
import seaborn as sns   # plotting

# Load CSV
df = pd.read_csv(
    '../../../src/data/Catalan_Referendum_Twitter_corpus.csv',
    encoding = 'latin',  # non-utf-8 encoding
    delimiter = ';',
)

# Preview data
df.head()
```

</details>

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
      <th>lang</th>
      <th>retweet_count</th>
      <th>favorite_count</th>
      <th>is_quote_status</th>
      <th>num_hashtags</th>
      <th>num_urls</th>
      <th>num_mentions</th>
      <th>interval_time</th>
      <th>positive_words_iSOL</th>
      <th>negative_words_iSOL</th>
      <th>positive_words_NRC</th>
      <th>negative_words_NRC</th>
      <th>positive_words_mlSenticon</th>
      <th>negative_words_mlSenticon</th>
      <th>verified_user</th>
      <th>followers_count_user</th>
      <th>friends_count_user</th>
      <th>listed_count_user</th>
      <th>favourites_count_user</th>
      <th>statuses_count_user</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>es</td>
      <td>0</td>
      <td>0.0</td>
      <td>False</td>
      <td>2.0</td>
      <td>0</td>
      <td>0.0</td>
      <td>tarde-noche</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>1.0</td>
      <td>0</td>
      <td>0.0</td>
      <td>False</td>
      <td>459.0</td>
      <td>741.0</td>
      <td>4.0</td>
      <td>140.0</td>
      <td>2880.0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>es</td>
      <td>0</td>
      <td>1.0</td>
      <td>False</td>
      <td>1.0</td>
      <td>1</td>
      <td>0.0</td>
      <td>tarde-noche</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>1.0</td>
      <td>0</td>
      <td>0.0</td>
      <td>False</td>
      <td>7995.0</td>
      <td>996.0</td>
      <td>194.0</td>
      <td>10335.0</td>
      <td>23859.0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>es</td>
      <td>3</td>
      <td>5.0</td>
      <td>False</td>
      <td>1.0</td>
      <td>1</td>
      <td>0.0</td>
      <td>tarde-noche</td>
      <td>1.0</td>
      <td>1.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>1</td>
      <td>0.0</td>
      <td>True</td>
      <td>151704.0</td>
      <td>2201.0</td>
      <td>250.0</td>
      <td>10321.0</td>
      <td>229298.0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>es</td>
      <td>0</td>
      <td>1.0</td>
      <td>False</td>
      <td>1.0</td>
      <td>0</td>
      <td>0.0</td>
      <td>tarde-noche</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0</td>
      <td>0.0</td>
      <td>False</td>
      <td>2199.0</td>
      <td>1641.0</td>
      <td>7.0</td>
      <td>2386.0</td>
      <td>49363.0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>es</td>
      <td>0</td>
      <td>0.0</td>
      <td>False</td>
      <td>2.0</td>
      <td>1</td>
      <td>0.0</td>
      <td>tarde-noche</td>
      <td>0.0</td>
      <td>2.0</td>
      <td>0.0</td>
      <td>2.0</td>
      <td>0</td>
      <td>1.0</td>
      <td>False</td>
      <td>1319.0</td>
      <td>170.0</td>
      <td>22.0</td>
      <td>962.0</td>
      <td>2410.0</td>
    </tr>
  </tbody>
</table>
</div></div>

## Data Processing {#data-processing}

<details class="fold"><summary>Code</summary>

```python
## Drop missing values (see Appendix II)
df = df.dropna()

## Sample 1000 rows and reset index
df = df.sample(1000, random_state = 32).reset_index(drop = True)

## Rename columns for readability
# 1) unify favorite/favourites spelling
# 2) clarify statuses_count_user
df = df.rename(
    columns = {
        'favorite_count':'like_count',
        'favourites_count_user':'likes_count_user',
        'statuses_count_user':'tweets_count_user',
    }
)
```

</details>

### Setting Count Attributes {#setting-count-attributes}

<details class="fold"><summary>Code</summary>

```python
# Inspect attribute datatypes
df.info()
```

</details>

````out
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 1000 entries, 0 to 999
Data columns (total 20 columns):
 #   Column                     Non-Null Count  Dtype  
---  ------                     --------------  -----  
 0   lang                       1000 non-null   object 
 1   retweet_count              1000 non-null   object 
 2   like_count                 1000 non-null   float64
 3   is_quote_status            1000 non-null   object 
 4   num_hashtags               1000 non-null   float64
 5   num_urls                   1000 non-null   object 
 6   num_mentions               1000 non-null   float64
 7   interval_time              1000 non-null   object 
 8   positive_words_iSOL        1000 non-null   float64
 9   negative_words_iSOL        1000 non-null   float64
 10  positive_words_NRC         1000 non-null   float64
 11  negative_words_NRC         1000 non-null   float64
 12  positive_words_mlSenticon  1000 non-null   object 
 13  negative_words_mlSenticon  1000 non-null   float64
 14  verified_user              1000 non-null   object 
 15  followers_count_user       1000 non-null   float64
 16  friends_count_user         1000 non-null   float64
 17  listed_count_user          1000 non-null   float64
 18  likes_count_user           1000 non-null   float64
 19  tweets_count_user          1000 non-null   float64
dtypes: float64(13), object(7)
memory usage: 156.4+ KB
````

<figure id="fig-datatypes-attributes"><img src="files/fig1-datatypes-attributes.png" alt="Datatypes and Attributes" loading="lazy"><figcaption>Figure 1: Datatypes and Attributes</figcaption></figure>

<details class="fold"><summary>Code</summary>

```python
## Check dtypes of 3 object-type count attributes
print(df[['retweet_count', 'num_urls', 'positive_words_mlSenticon']].dtypes)

print("")

## Confirm all values are numeric strings (safe to cast with .astype())
print(
    df['retweet_count'].str.isnumeric().all(),
    df['num_urls'].str.isnumeric().all(),
    df['positive_words_mlSenticon'].str.isnumeric().all()
)

## Cast all count attributes to int
# object -> int
df[[
    'retweet_count', 'num_urls', 'positive_words_mlSenticon',
]] = df[[
    'retweet_count', 'num_urls', 'positive_words_mlSenticon',
]].astype(int)

# float -> int
float_cols = df.select_dtypes(include='float').columns  # all float columns
df[float_cols] = df[float_cols].astype(int)
```

</details>

````out
retweet_count                object
num_urls                     object
positive_words_mlSenticon    object
dtype: object

True True True
````

### Setting Boolean Attributes {#setting-boolean-attributes}

<details class="fold"><summary>Code</summary>

```python
# Confirm bool columns only contain 'True'/'False' strings
print(df['is_quote_status'].unique())
print(df['verified_user'].unique())

# Cast string bool columns to bool
df['is_quote_status']=df['is_quote_status'].map({'True':True, 'False':False})
df['verified_user']=df['verified_user'].map({'True':True, 'False':False})
```

</details>

````out
['False' 'True']
['False' 'True']
````

## Data Visualisation {#data-visualisation}

### Sentiment Distribution {#sentiment-distribution}

<details class="fold"><summary>Code</summary>

```python
## Melt sentiment word count columns to long format for visualisation
# value_vars: all sentiment count columns (positive/negative for each lexicon)
# var_name: stores original column name (encodes sentiment and source)
# value_name: stores the corresponding count
df_melted = df.melt(
    value_vars = [
        'positive_words_iSOL','negative_words_iSOL',
        'positive_words_NRC','negative_words_NRC',
        'positive_words_mlSenticon','negative_words_mlSenticon',
    ],
    var_name = 'sentiment_and_source',
    value_name = 'count',
)

df_melted.head()  # initial melt result, before further processing
```

</details>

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
      <th>sentiment_and_source</th>
      <th>count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>positive_words_iSOL</td>
      <td>0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>positive_words_iSOL</td>
      <td>0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>positive_words_iSOL</td>
      <td>0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>positive_words_iSOL</td>
      <td>0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>positive_words_iSOL</td>
      <td>0</td>
    </tr>
  </tbody>
</table>
</div></div>

<details class="fold"><summary>Code</summary>

```python
## Add sentiment column (positive/negative)

# each returns a boolean Series checking 
# if sentiment_and_source contains the keyword
is_positive = df_melted['sentiment_and_source'].str.contains('positive')
is_negative = df_melted['sentiment_and_source'].str.contains('negative')

# assign 'positive'/'negative' to the new sentiment column by index
df_melted.loc[df_melted[is_positive].index,'sentiment'] = 'positive'
df_melted.loc[df_melted[is_negative].index,'sentiment'] = 'negative'

## Add source column (lexicon name)
is_iSOL = df_melted['sentiment_and_source'].str.contains('iSOL')
is_NRC = df_melted['sentiment_and_source'].str.contains('NRC')
is_mlSenticon = df_melted['sentiment_and_source'].str.contains('mlSenticon')
df_melted.loc[df_melted[is_iSOL].index,'source'] = 'iSOL'
df_melted.loc[df_melted[is_NRC].index,'source'] = 'NRC'
df_melted.loc[df_melted[is_mlSenticon].index,'source'] = 'mlSenticon'

## Drop the now-redundant sentiment_and_source column
df_melted = df_melted.drop(columns = 'sentiment_and_source')
df_melted.head()  # sentiment and source are now separate columns

##############################################################################
## Set seaborn theme and plot bar chart

sns.set_theme(font = 'Arial', font_scale = 1.2, style = 'whitegrid')

sns.barplot(
    data = df_melted, x = 'source', y = 'count', hue = 'sentiment', 
    # palette: salmon (warm) for positive, royalblue (cool) for negative
    palette = ['salmon', 'royalblue'], errorbar = None,
)
plt.title('Online Sentiment towards the Catalan Referendum')
plt.ylim(0, 0.7)  # set y-axis range
plt.xlabel('Emotion Analysis Lexicon')
plt.ylabel('Average Emotional Word Count')
plt.legend(title = 'Sentiment')
plt.show()
```

</details>

<figure id="fig-sentiment-bar" style="max-width:599px"><img src="./index_files/figure-html/fig-sentiment-bar-output-1.png" alt="Online Sentiment towards the Catalan Referendum" loading="lazy"><figcaption>Figure 2: Online Sentiment towards the Catalan Referendum</figcaption></figure>

[Figure 2](#fig-sentiment-bar) presents the average counts of emotional words detected from the selected tweets about the Catalan referendum, divided by three emotion analysis lexicons: iSOL, NRC, and mlSenticon. Positive and negative sentiments are distinguished by different colours, where a warm red colour ‘salmon’ is assigned to positive ones and a cool blue colour ‘royalblue’ to negative ones, which are two predefined colours in Matplotlib (Matplotlib Development Team, n.d.). They are moderate in saturation and intensity, avoiding eye strain of audiences (Wilke, 2019, 19.1). Additionally, the colour assignment is intuitive because their temperature tendency typically corresponds to their allocated sentiments (Hanada, 2018), enhancing the ‘data-ink ratio’ of this plot (Wilke, 2019, 23).

Overall, the number of negative words consistently exceeds that of positive ones, reflecting the relatively negative online public attitude towards the Catalan referendum.

Regarding the performance of each lexicon, NRC possibly has the most balanced performance in determining the emotional tendency of discourse reflected by the bar chart. Conversely, mlSenticon is likely less effective in this work, inferred from its lowest figure for both sentiments.

### Popularity Distribution {#popularity-distribution}

The formula below is introduced to calculate the *popularity* (Riquelme & González-Cantergiani, 2016, pp. 6, 11) of tweet authors:

$$Popularity(i) = 1 - e^{-λ·Fi} $$

*Popularity* indicates how popular a user could be, where *e* is the base of the natural logarithm, λ is a constant. The introduction of *popularity* aims to create an attribute storing ratio data reasonably distributed in histograms, since the original ratio attributes (e.g. follower count) seem too scattered to view.

<details class="fold"><summary>Code</summary>

```python
## Define popularity calculation function
# F1: author follower count; e ≈ 2.718, λ = 0.001
def calc_popularity(F1):
    result = 1 - 2.718 ** (-0.001*F1)
    return result

## Add popularity column
# apply calc_popularity row-wise to followers_count_user
df['popularity'] = df['followers_count_user'].apply(calc_popularity)

## Define overall_sentiment function (based on iSOL lexicon)
def determ_sentiment(row):
    if row['positive_words_iSOL'] > row['negative_words_iSOL']:
        return 'positive'
    elif row['positive_words_iSOL'] < row['negative_words_iSOL']:
        return 'negative'
    else:
        return 'neutral'

## Add overall_sentiment column
# axis=1: apply function row-wise
df['overall_sentiment'] = df.apply(determ_sentiment, axis=1)

## Plot author popularity distribution histogram
ax = sns.histplot(
    data = df, x = 'popularity',
    hue = 'overall_sentiment',
    hue_order = ['neutral', 'positive', 'negative'],
    # palette: colors map intuitively to sentiment
    palette = ['lightgray', 'salmon', 'royalblue'],
    multiple = 'stack',  # stack groups
    alpha = 0.9  # transparency
)

# update legend title (see Appendix III)
ax.get_legend().set_title('Overall Sentiment')
plt.title('Author Popularity Distribution Histogram')
plt.xlabel('Author Popularity')
plt.ylabel('Tweet Count')
plt.ylim((0, 300))  # set y-axis range
plt.show()
```

</details>

<figure id="fig-popularity-hist" style="max-width:604px"><img src="./index_files/figure-html/fig-popularity-hist-output-1.png" alt="Author Popularity Distribution Histogram" loading="lazy"><figcaption>Figure 3: Author Popularity Distribution Histogram</figcaption></figure>

[Figure 3](#fig-popularity-hist) shows the distribution of author *popularity* among tweets, grouped by sentiments. Overall, most participants are at the lowest levels of *popularity*, and the number of tweets gradually decreases with the author *popularity* increasing, until the figure for *popularity* reaches its highest levels. Moreover, the majority of tweets are neutral, while negative contributions are more prevalent than positive ones.

## Reflection {#reflection}

These two plots only analyse a limited number of attributes in the dataset, where there is room for improvement. Other attributes could have also been employed in visualisation since their data types have been processed. For instance, basic information attributes such as retweet count and like count can be used to estimate the engagement of each tweet, with a histogram as visualisation.

## Conclusion {#conclusion}

This project analyses the overall online attitude towards the Catalan referendum and compares three lexicons' performance by a bar plot, where the public attitude tends to be negative, and the NRC lexicon seems the most balanced. Additionally, users with lower *popularity* contributed the most presented by a histogram showing the distribution of user *popularity* divided by the attitude orientation of each tweet.

## References {#references .unnumbered}

<div class="refs">
<div id="ref-hanada2018" class="csl-entry" role="listitem">
Hanada, M. (2018). Correspondence analysis of color–emotion
associations. <em>Color Research &amp; Application</em>, <em>43</em>(2),
224–237. <a
href="https://doi.org/10.1002/col.22171">https://doi.org/10.1002/col.22171</a>
</div>
<div id="ref-jimenezZafra2021" class="csl-entry" role="listitem">
Jiménez-Zafra, S. M. et al. (2021). <em>Catalan <span>Referendum</span>
<span>Twitter</span> corpus</em>. Zenodo. <a
href="https://doi.org/10.5061/dryad.stqjq2c24">https://doi.org/10.5061/dryad.stqjq2c24</a>
</div>
<div id="ref-matplotlibColors" class="csl-entry" role="listitem">
Matplotlib Development Team. (n.d.). <em>List of named colors —
<span>Matplotlib</span> 3.9.3 documentation</em>. Retrieved October 29,
2024, from <a
href="https://matplotlib.org/3.9.3/gallery/color/named_colors.html">https://matplotlib.org/3.9.3/gallery/color/named_colors.html</a>
</div>
<div id="ref-riquelme2016" class="csl-entry" role="listitem">
Riquelme, F., &amp; González-Cantergiani, P. (2016). Measuring user
influence on <span>Twitter</span>: <span>A</span> survey.
<em>Information Processing &amp; Management</em>, <em>52</em>(5),
949–975. <a
href="https://doi.org/10.1016/j.ipm.2016.04.003">https://doi.org/10.1016/j.ipm.2016.04.003</a>
</div>
<div id="ref-wilke2019" class="csl-entry" role="listitem">
Wilke, C. O. (2019). <em>Fundamentals of data visualization:
<span>A</span> primer on making informative and compelling figures</em>.
O’Reilly Media. <a
href="https://clauswilke.com/dataviz/">https://clauswilke.com/dataviz/</a>
</div>
</div>

## Appendix I: Attributes Description {#appendix-attributes .unnumbered}

Below is the overall instruction of [the original dataset](https://zenodo.org/records/4750661) and description of each attribute offered by the dataset provider.

> This corpus consists of 46,962 tweets related to the Catalan referendum, a very controversial topic in Spain due to it was an independence referendum called by the Catalan regional government and suspended by the Constitutional Court of Spain after a request from the Spanish government. All the tweets were downloaded on October 1, 2017 with the hashtags #CatalanReferendum or #ReferendumCatalan. Later, we collected features of these tweets on October 31, 2017 in order to analyze their virality. Each item in this collection is made up of the features we used from each tweet to perform the virality analysis.

### Tweet Metadata Attributes {#tweet-metadata-attributes .unnumbered}

| Attribute | Description |
|---------------------------------|---------------------------------------|
| `lang` | Tweet language |
| `retweet_count` | Total number of retweets recorded for a given tweet. |
| `favourite_count`<br>(renamed as `like_count`) | Total number of favourites recorded for a given tweet. |
| `is_quote_status` | Whether a tweet includes a quote of another tweet. |
| `num_hashtags` | Total number of hashtags in the tweet. |
| `num_urls` | Total number of URLs in the tweet. |
| `num_mentions` | Total number of users mentioned in the tweet. |
| `interval_time` | Interval of the day on which the tweet was published (morning 06:00–12:00, afternoon 12:00–18:00, evening 18:00–00:00, or night 00:00–06:00). |

### Emotional Word Count Attributes {#emotional-word-count-attributes .unnumbered}

| Attribute | Description |
|---------------------------------|---------------------------------------|
| `positive_words_iSOL` | Total number of positive words found in the tweet using iSOL lexicon. |
| `negative_words_iSOL` | Total number of negative words found in the tweet using iSOL lexicon. |
| `positive_words_NRC` | Total number of positive words found in the tweet using NRC lexicon. |
| `negative_words_NRC` | Total number of negative words found in the tweet using NRC lexicon. |
| `positive_words_mlSenticon` | Total number of positive words found in the tweet using ML-SentiCon lexicon. |
| `negative_words_mlSenticon` | Total number of negative words found in the tweet using ML-SentiCon lexicon. |

### Author Metadata Attributes {#author-metadata-attributes .unnumbered}

| Attribute | Description |
|---------------------------------|---------------------------------------|
| `verified_user` | Whether the tweet is from a verified user. |
| `followers_count_user` | Total number of users who follow the author of a tweet. |
| `friends_count_user` | Total number of friends that the author is following. |
| `listed_count_user` | Total number of lists that include the author of a tweet. |
| `favourites_count_user`<br>(renamed as `likes_count_user`) | Total number of favourited tweets by a user. |
| `statuses_count_user`<br>(renamed as `tweets_count_user`) | Total number of tweets made by the author since the creation of the account. |

## Appendix II: Validating Values Before Modifying Data Types {#appendix-data-types .unnumbered}

In the beginning, only missing data of certain subsets were dropped via `.dropna()` method ([Figure 4](#fig-drop-na)).

<figure id="fig-drop-na"><img src="files/fig4-drop-na-from-col.png" alt="Dropping NAs from certain columns only" loading="lazy"><figcaption>Figure 4: Dropping NAs from certain columns only</figcaption></figure>

However, errors occurred subsequently when modifying data types via `.astype()` method ([Figure 5](#fig-astype-error)).

<figure id="fig-astype-error"><img src="files/fig5-error-astype-int.png" alt="Error when using .astype(int)" loading="lazy"><figcaption>Figure 5: Error when using <code>.astype(int)</code></figcaption></figure>

It was because the strings in those attributes were not all numerical, in which case the strings cannot be directly changed into integers via `.astype(int)` ([Figure 6](#fig-non-num-str)).

<figure id="fig-non-num-str"><img src="files/fig6-check-non-num-str.png" alt="Check non-numerical strings" loading="lazy"><figcaption>Figure 6: Check non-numerical strings</figcaption></figure>

Therefore, it is necessary to check if all strings are numerical before applying methods to change the data type. Moreover, it was found that if all missing values were dropped initially via simply `.dropna()` (no keyword arguments), the probability of not returning errors would significantly increase.

## Appendix III: Modifying Seaborn Histogram Legend {#appendix-legend .unnumbered}

[Figure 3](#fig-popularity-hist) (histogram of author *popularity*) was plotted via the seaborn function `.histplot()`, grouped in colours by defining the `hue` parameter ([Figure 7](#fig-first-attempt)). By this means, the legend was automatically generated, with the column label ‘overall_sentiment’ as the title. However, it does not make much sense as a title. The `plt.legend()` was thus employed aiming at changing the legend title and maintaining all other information. Nevertheless, it did not work perfectly with the legend as shown below. It is supposed that the error might be because there were conflicts between the legend automatically generated by Seaborn and the manually added legend via `plt.legend()` function.

<figure id="fig-first-attempt"><img src="files/fig7-first-attempt.png" alt="First Attempt" loading="lazy"><figcaption>Figure 7: First Attempt</figcaption></figure>

Therefore, the `plt.legend()` argument was changed into the `ax.get_legend().set_title()` argument, which detected the generated legend in this plot, and then set a new title to it.
