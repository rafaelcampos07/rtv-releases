"""Notas oficiais do IMDb (datasets.imdbws.com) em 200 arquivos pequenos para o RTV da Roku.

Cada arquivo ratings/NNN.txt tem as linhas "id nota" (ex.: "14850054 5.2") dos títulos com
pelo menos 100 votos cujo número tt % 200 == NNN. A Roku baixa só o arquivo do título que precisa.
"""
import gzip, os, urllib.request

URL = "https://datasets.imdbws.com/title.ratings.tsv.gz"
OUT = "out/ratings"
N = 200
os.makedirs(OUT, exist_ok=True)
buckets = [[] for _ in range(N)]
with urllib.request.urlopen(URL, timeout=120) as r, gzip.open(r, "rt", encoding="utf-8") as f:
    next(f)
    for line in f:
        tconst, rating, votes = line.rstrip("\n").split("\t")
        if int(votes) < 100:
            continue
        n = int(tconst[2:])
        buckets[n % N].append(f"{n} {rating}")
total = 0
for i, b in enumerate(buckets):
    with open(f"{OUT}/{i:03d}.txt", "w", encoding="ascii") as w:
        w.write("\n".join(b) + "\n")
    total += len(b)
print("títulos:", total)
