# relate

Relate is an open-source Python package for investigating the relationships between different versions of a text. 

It was designed to handle the most complicated textual histories in the world, such as the different New Testament manuscript traditions. Relate can automatically process vast amounts of textual data efficiently, without unnecessary user intervention. 

It takes a plain-text file as input, estimates distances between strings (texts) using token-based string similarity metrics, generates a symmetric matrix of pairwise distances between the strings, and returns a network that depicts the relationships between different versions (e.g., manuscripts) of a text.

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

The distance matrix method automatically arranges the estimated values into a symmetric matrix. The input data should be arranged as follows:

```python
text1 = 'The quick brown fox jumps over the lazy dog'
text2 = 'The slow brown fox jumps over the lazy dog'
text3 = 'The brown fox jumps over the lazy cat'
text4 = 'The quick brown fox jumps over the lazy cat'

# Arrange all texts into two tuples:
texts = (text1,text2,text3,text4)
# Names or IDs of the analyzed texts
names = ('text1','text2','text3','text4')
```

The method returns a distance matrix (values taken directly from the string metrics) using the Pandas DataFrame:

```python
DM = [[100 - sorensen_dice(a, b) for a in texts] for b in texts]
if names is None:
    names = [f"text_{i+1}" for i in range(len(texts))]
matrix = (pd.DataFrame(DM, columns=names, index=names))
print(matrix)
           text1      text2      text3  text4
text1   0.000000  25.000000  33.333333   12.5
text2  25.000000   0.000000  33.333333   37.5
text3  33.333333  33.333333   0.000000   20.0
text4  12.500000  37.500000  20.000000    0.0
```

This matrix can then be used to construct a network. Relate generates networks using the NeighborNet algorithm. This algorithm has been proven to handle large, complicated manuscript traditions ([Hyytiäinen, McCollum and Finney 2026](https://academic.oup.com/dsh/article/41/2/759/8540381)). For more about the algorithm used, see [here](https://en.wikipedia.org/wiki/Neighbor-net).

<img width="2000" height="1386" alt="Network" src="https://github.com/user-attachments/assets/3d9d26e9-4f4a-48ae-b0fe-533aa60b99e4" />


