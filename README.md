# relate

Relate is an open-source Python package for investigating the relationships between different versions of a text. It takes a plain text file as input, estimates distances between strings (texts) using token-based string similarity metrics, generates a symmetric matrix of pairwise distances between the strings, and returns a network that depicts the relationships between different versions (e.g., manuscripts) of a text.

The package contains the following methods: 

The shingle method divides or tokenizes a text into shingles of word length k, as specified by the user. For more information about the shingling method, see [here](https://en.wikipedia.org/wiki/W-shingling).

```python
length = 2
string = 'The quick brown fox jumps over the lazy dog'
words = string.split()
shingle = [' '.join(words[i:i + length]) for i in range(len(words) - (length - 1))]
print(shingle)
['The quick', 'quick brown', 'brown fox', 'fox jumps', 'jumps over', 'over the', 'the lazy', 'lazy dog']
```

The distance between pairs of tokenized strings is estimated using the token-based string metric, the Sørensen-Dice coefficient. This string metric has been found to be the most useful when applied to textual data ([Hyytiäinen 2023](https://academic.oup.com/dsh/article/38/1/151/6599052)). For more information about the used string metrics, see [here](https://en.wikipedia.org/wiki/String_metric).

```python
string_a = 'The quick brown fox jumps over the lazy dog'
string_b = 'The slow brown fox jumps over the lazy dog'
shingle1 = shingle(string_a)
shingle2 = shingle(string_b)
intersection = len(set(shingle1) & set(shingle2))
total = len(set(shingle1)) + len(set(shingle2))
print((2 * intersection / total) * 100 if total > 0 else 0)
75.0
```
or 
```python
# An example of using the token-based metrics
from relate import shingle, metrics
# Select the shingle length 
shingle.length = 2
# Select the shingle type: 'letters' or 'words'
metrics.shingle = shingle.select['letters']
# Select preferable token-based metrics from three options: 'jaccard', 'overlap', 'sorensen_dice'
measure = metrics.select['sorensen_dice']
print(measure(text1, text2))
58.333333
```
The matrixes module automatically arranges the estimated values into a symmetric matrix. All punctuation marks and capitals should be removed from the texts and the pronunciation standardized. The data should be arranged as following:

```python
text1 = 'the fox jumps'
text2 = 'the fox waits'
text3 = 'one fox jumps'
text4 = 'second fox waits'
# Arrange all texts into two tuples:
texts1 = (text1,text2,text3,text4)
texts2 = (text1,text2,text3,text4)
# Names or IDs of the analyzed texts
matrixes.names = ('text1','text2','text3','text4')
```
The module returns a similarity matrix (values taken directly from the string metrics), a distance matrix (1-string metric) with or without standardizing function:
![image](https://user-images.githubusercontent.com/79587588/114005450-38afd400-9868-11eb-97ff-dca35310751a.png) 
estimated value - mean / standard deviation
```python
from relate import shingle, metrics, matrixes
# Select the shingle length
shingle.length = 2
# Select the shingle type
metrics.shingle = shingle.select['letters']
# Select used similarity metrics
measure = metrics.select['sorensen_dice']
# Select the type of values used in the matrix: 'similarity', 'distance', 'st_similarity', 'st_distance'.
matrix = matrixes.select['distance']
result = matrix(measure,texts1, texts2)
print(result)
            text_1     text_2     text_3     text_4
text_1   0.000000  41.666667  16.666667  70.370370
text_2  41.666667   0.000000  58.333333  33.333333
text_3  16.666667  58.333333   0.000000  62.962963
text_4  70.370370  33.333333  62.962963   0.000000
```
Symmetric matrix organizes and visualizes the data in a clear manner. However, one may wish to manipulate the output. For instance, some require the upper half of the matrix only:

```python
import numpy as np
print(np.triu(result))
[[ 0.       41.666667 16.666667 70.37037 ]
 [ 0.        0.       58.333333 33.333333]
 [ 0.        0.        0.       62.962963]
 [ 0.        0.        0.        0.      ]]
```
Or print the data as condensed matrix using scipy:

```python
import scipy.spatial.distance as ssd
result = ssd.squareform(result)
print(result)
[41.666667 16.666667 70.37037  58.333333 33.333333 62.962963]
```

This, on the other hand, can be used as input in scipy hierarchical clustering algorithms: 

```python
from matplotlib import pyplot as plt
import scipy.cluster.hierarchy as sch

dendrogram = sch.dendrogram(sch.linkage(result, method='ward'), labels = names, leaf_font_size= 10, orientation = 'top',
                      color_threshold = 2, leaf_rotation=45)
plt.show()
```
![image](https://user-images.githubusercontent.com/79587588/114025796-3193c080-987e-11eb-84c5-fb224ca04662.png)

