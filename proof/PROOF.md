# Two orthogonal non-Latin Italian squares in every order from five onward

**Theorem.** For every integer $n\ge 5$ there exist two orthogonal Italian squares of order $n$, each containing a negative entry. This answers both versions of Problem 8.1 in Ernst, Lia, O’Brien, Sheekey and Zumbrägel.

An Italian square has an array $P_a(i,j)$ of entries $0,1,-1$ whose nonzeros along every row, column and symbol line alternate, beginning and ending with $+1$. A Latin square has only $0,1$ entries in this representation. Orthogonality means $\sum_{i,j}P_a(i,j)Q_b(i,j)=1$ for every ordered pair of plane indices $a,b$.

### Filling a common hole

Suppose there is a pair of incomplete mutually orthogonal Latin squares of order $n$ with a common hole of order $h$, and a pair $P,Q$ of orthogonal Italian squares of order $h$. Then there is a pair of orthogonal Italian squares of order $n$. Each member inherits every negative entry of the corresponding filling.

To prove this, label the hole rows, columns and symbols $H=\{1,\ldots,h\}$, independently relabelling the two symbol sets if necessary. The incomplete squares are ordinary Latin squares away from the common empty subarray $H\times H$. Each hole row and hole column already contains each outside symbol exactly once and no hole symbols. Each outside row or column contains every symbol exactly once. In the superposition of the two incomplete squares, every ordered pair of symbols outside $H\times H$ occurs once and no pair inside $H\times H$ occurs. These statements are precisely the incomplete-MOLS conditions.

Keep the ordinary entries everywhere outside the hole. Inside it, place the entire signed cubes $P,Q$ using the first $h$ planes and set all other coefficients there to zero. For a hole symbol, on a hole row or column all nonzeros come from the filling, so they alternate. On an outside row or column the symbol still has a unique positive. For an outside symbol every row and column still has a unique positive. A vertical line at a filled cell is a line of the filling followed by zeros. At any other cell it has a single positive. This proves all three alternation requirements and preserves negative entries.

For plane indices $a,b\in H$, the partial squares contribute zero to the plane inner product, and the filling contributes exactly one by orthogonality of $P,Q$. For any other ordered pair the outer squares contribute one, while the hole contributes zero because at least one of its planes vanishes there. These two cases exhaust the $n^2$ products.

### Coverage of all orders

Heinrich and Zhu studied small aligned subsquares and completed the classical existence classification. In incomplete-square form, Theorem 1.2 of Colbourn and Zhu gives two incomplete mutually orthogonal Latin squares with a hole of order $h$ whenever $n\ge 3h$, except $(n,h)=(6,1)$. Ernst et al. give a pair of orthogonal Italian squares, both non-Latin, at order five in Theorem 7.7. Apply the filling lemma with $h=5$. It covers every $n\ge 15$, including equality. It makes no divisibility assumption on $n$.

For $5\le n<15$, Theorem 7.7 with multiplier one supplies $5,6,7,11$. The six remaining orders $8,9,10,12,13,14$ have explicit pairs in the accompanying finite certificate. For each square the verifier checks the order and shape, the signed entries, every line in the three directions, and that a negative entry occurs. For each pair it checks every one of the $n^2$ integer plane inner products. The row data, a short verifier and the results are supplied, so this finite part can be checked without rerunning a search. This proves the theorem. The order-13 existence conclusion also follows from the earlier [fixed-diamond classification](https://doi.org/10.5281/zenodo.24639736).

### How the finite certificates were constructed

The six finite pairs can be checked directly. Their construction starts with two ordinary orthogonal Latin squares. On each square select two symbol planes and add a signed six-cell cycle to one and its negative to the other. The cycle has three positive and three negative cells, balanced on every row and column, and it has zero sum against each plane of the other original Latin square. Choose the two cycles with zero mutual inner product. Bilinearity now preserves pairwise orthogonality. A common ordering of rows and columns and a separate symbol ordering for each square ensure alternation. The certificate records the final ordered entries, which also verify these properties without assumptions on the construction.

### Sources

- A. Ernst, S. Lia, C. O’Brien, J. Sheekey and J. Zumbrägel. *Generalising Latin square orthogonality and Frobenius–König with alternating sign matrices*, Theorem 7.7 and Problem 8.1, 2026. [Primary paper](https://arxiv.org/pdf/2606.25884#page=26).
- K. Heinrich and L. Zhu. *Orthogonal Latin squares with small subsquares* (1983). [DOI](https://doi.org/10.1007/BFb0071533).
- K. Heinrich and L. Zhu. *Existence of orthogonal Latin squares with aligned subsquares*. Discrete Mathematics 59 (1986), 69–78. [DOI](https://doi.org/10.1016/0012-365X(86)90070-1).
- C. J. Colbourn and L. Zhu. *Existence of six incomplete MOLS*. Australasian Journal of Combinatorics 12 (1995), 175–191. Definition and Theorem 1.2, pp. 175–176. [Article](https://ajc.maths.uq.edu.au/pdf/12/ajc-v12-p175.pdf).
- The order-ten and order-fourteen ordinary Latin seeds come from the SageMath design database. Its order-ten file credits the CECM collection; Ian Wanless supplied the order-fourteen data, and Dragomir Todorov established the existence of four order-fourteen MOLS. [SageMath design database](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/designs/database.html) · [Wanless’s MOLS data](https://users.monash.edu.au/~iwanless/data/MOLS/).


### Appendix. Explicit finite witnesses

Each line below is one row. A lowercase letter is a positive entry in the corresponding symbol plane, with a = 1, b = 2, and so on. An uppercase letter denotes a negative entry. For example a cell written aCd has a positive in planes 1 and 4 and a negative in plane 3. Spaces separate cells. All omitted coefficients are zero. The [JSON file](../object/witnesses.json) uses signed decimal integers for the same data.

#### Order 8

Square 1

```text
d a h   f   c e b g
g e b   c   f a h d
b c g   e aCd f c h
e g c bCd cDh d f a
c b e   g   d h a f
a d f cDh   b g d e
h f d   a   e c g b
f h a   d   g b e c
```

Square 2

```text
a b   c e h   f d g
b a   e c d   g h f
c e aCd b f   h g c
h d   f g a   c b e
g f   c h e bCd c a
d h   g f b cDe a d
e c   b a g   d f h
f g   h d c   a e b
```


#### Order 9

Square 1

```text
e   d   b a f   h g i c
f   e   c b d   i h g a
d cDf aCd c e   g i h b
b   a   i h c   d f e g
c bCd   g i a cDe d f h
g   i   f e h   b a c d
a   c   h g b   f e d i
h   g   c f i   d b a e
i   h   e d g   a c b f
```

Square 2

```text
a e b   d   f i h c g
e f d   g   a h c i b
f a g   b   e c i h d
d i a cDe   h d g b f
i h e   f   c g b d a
c g i   h bCd f a e c
h c f aCd cDi b d g e
g b h   c   d a e f i
b d c   i   g e f a h
```


#### Order 10

Square 1

```text
h c g   b d   i   f a e j
b i a   e g   c   d h j f
j b e aBc h bCf   i g d c
i g c bCj f   h   c e a d
d j i   f b aBc bCe c h g
c f j   i a   d   h b g e
f a d   h e   b   g j c i
a e b   g i   j   c d f h
e h f   d c   g   j i b a
g d h   c j   e   a f i b
```

Square 2

```text
j a   f d b   g e   h i c
h b   c a i   d f   e g j
f g   b j h   c a   d e i
i j   e b a   f c   g d h
d e   h i f   b j   c a g
b h aBj e g   i d   b c f
g f   b c e aBj b   i h d
e d   i h c   b g aBj f b
c i   d g j   e h   f b a
a c   g f d   h i   b j e
```


#### Order 12

Square 1

```text
j e c h   d a   b   k i l f g
d g a b   h i   e   c l f k j
k l d a cDe h dEi   j b e g f
c f h i   a b   l   d e g j k
i c e f dEl g   k bDe j d h a
g b k d   j c   h   f a i l e
h j i e   b l   g   a f k c d
f i j c   k d aDe dEg h b e l
e h f j   g k   d   l c a i b
a k b l   i e   f   h g j d c
b d l g   e f   j   i k c a h
l a g k   f j   c   e d h b i
```

Square 2

```text
b h   e   d g k i c a f j l
j a   b   e c g k l d i h f
i g   f   l h j b a c e k d
k c   i   f a h j d l b g e
d f   g cDk e d a b i h l j
e j   d   a k i f g h l b c
h d cDj bCd l c g f e k a i
f k   l   c j b e h g d i a
c b aCd   h i f l k j c e g
g l   k   i d a h e f j c b
a e   h   j f l c i b g d k
l i   c   g b e d j k a f h
```


#### Order 13

Square 1

```text
m i a h   c   f j   l b g k e d
k f e b   l   a g   i c d h j m
i d k a   j   m b   g e c f h l
a k b j   d   h l   m g i e c f
h a j c   i   e d   f l m b g k
d l f k bDe dEi e   c h j m a g
f m h e   g   k c   d j l a b i
b e g l dEf   j m aDe i k c d h
j b l d   k cDe f dEh m a g i e
l g m f   e   d h   j a b i k c
e h c g   m   b i   k d f j l a
c j d i   a   g k   e f h l m b
g c i m   h   l a   b k e d f j
```

Square 2

```text
j c l   d k a   e h   g i f b m
a j d bDe i f   k m   d h l g c
g b i   h a e dEj l cDe f k m d
k e m   c l i   f b   a d h j g
f a b   g h l   i c   k m d e j
c m f   l e j   g i   b k a d h
e g h dEm f k aDe d   j l i c b
l f g   e m d   h j   i c b k a
h i j   a b m   d e   l g c f k
b d k   i j g   c f   m a e h l
i k c   j d h   l g   f b m a e
d l e   k c b   m a   h j g i f
m h a   f g c   b k   d e j l i
```


#### Order 14

Square 1

```text
m d i   n e   c a   j f h k g b l
b k m   a j   f l   h n g e i d c
g a h   l b   k c   d e j m n f i
c n l   e i   g f   m b d a k j h
i e g dEk f   m b aDe j l d c h n
h b d   f a   e k   l g c n j i m
n c a   j k   i e   g d m b h l f
d m b cDe n dEj i   k l f h a e g
a h c   d m bDe n   d k i f l g j
l i n   b h   d j   f m a g e c k
e f k   i l   n g   c h b j d m a
k j e   h g   l m   b c n i f a d
f l j   g d   a h   n i e c m k b
j g f   m c   h d   i a k l b n e
```

Square 2

```text
g   h e d   c f   i n k m l a b j
m   i n k   l a   d f e j g h c b
h   g c i aCd j cDn m b d e l f k
k   b h j   g m   e i c n f d a l
a   d f n   i c   l h g b k j e m
d cDf i l   m k bCd a n g c e j h
f   d j m cDe b   h l a k d i g n
l   a g e   j h   m k f c b n i d
b   j l g   d n   a e m i h c k f
e   l k h   n d   c b j a i f m g
n   m a f   k i   g d h e j b l c
c   k m a   b l   f j i h n g d e
j   n b c   f e   k g d l a m h i
i   e d b   h g   j c l f m k n a
```
