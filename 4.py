book = open('author1.txt').read().lower()
book2 = open('author2.txt').read().lower()
key = open('key.txt').read().lower()
alf = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
kindex = [alf.index(k) for k in key if k in alf]
shift = [alf.index(ch) for ch in book if ch in alf]
cipher = [alf[(shift[k] + kindex[k % len(kindex)]) % len(alf)] for k in range(len(shift))]
t1 = [(i, sum([x == i for x in cipher]) / len(cipher)) for i in alf]
t2 = [(i, sum([x == i for x in book2]) / len(book2)) for i in alf]
#print(t1)
#print(t2)
print(cipher)
