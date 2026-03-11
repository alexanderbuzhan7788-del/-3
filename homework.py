import random
import time
import matplotlib.pyplot as plt


# пример

n = 5
rebra = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]
vesa = [5, 4, 7, 3, 6]
B = 10

graf = []
for i in range(n):
    graf.append([])

for u, v in rebra:
    graf[u].append(v)
    graf[v].append(u)


# Функция: ищет вершины, которые ещё можно брать

def mozhno_brat(graf, vybrannye):
    zapret = []

    for x in vybrannye:
        if x not in zapret:
            zapret.append(x)

    for x in vybrannye:
        for sosed in graf[x]:
            if sosed not in zapret:
                zapret.append(sosed)

    dostupnye = []
    for i in range(len(graf)):
        if i not in zapret:
            dostupnye.append(i)

    return dostupnye


#  основной перебор ходов двух игроков

def igra(graf, vesa, vybrannye, igrok, ochki_p2):
    dostupnye = mozhno_brat(graf, vybrannye)

    if len(dostupnye) == 0:
        return ochki_p2

    if igrok == 2:
        luchshii = -1000000

        for v in dostupnye:
            rezultat = igra(graf, vesa, vybrannye + [v], 1, ochki_p2 + vesa[v])

            if rezultat > luchshii:
                luchshii = rezultat

        return luchshii

    else:
        luchshii = 1000000

        for v in dostupnye:
            rezultat = igra(graf, vesa, vybrannye + [v], 2, ochki_p2)

            if rezultat < luchshii:
                luchshii = rezultat

        return luchshii


# Решение примера

print("РЕШЕНИЕ ПЕРВОГО ПРИМЕРА")
print("n =", n)
print("rebra =", rebra)
print("vesa =", vesa)
print("B =", B)

otvet = igra(graf, vesa, [], 1, 0)

if otvet >= B:
    print("ДА")
else:
    print("НЕТ")

print("Гарантированный результат P2 =", otvet)

print("\n")

# Ответ:
# Здесь программа решает один конкретный пример.
# P1 ходит первым P2 пытается набрать не меньше B
# После выбора вершины ее и соседей брать уже нельзя.


# Эксперимент

random.seed(42)

razmery = [4, 5, 6, 7, 8]
mat_ozhidaniya = []
sko_vremena = []
vremena_dlya_gistogrammy = []

for n in razmery:
    vse_vremena = []

    for test in range(10):
        rebra = []
        for i in range(n):
            for j in range(i + 1, n):
                if random.random() < 0.3:
                    rebra.append((i, j))

        vesa = []
        for i in range(n):
            vesa.append(random.randint(1, 10))

        B = sum(vesa) // 3

        graf = []
        for i in range(n):
            graf.append([])

        for u, v in rebra:
            graf[u].append(v)
            graf[v].append(u)

        start = time.perf_counter()
        igra(graf, vesa, [], 1, 0)
        finish = time.perf_counter()

        t = finish - start
        vse_vremena.append(t)

        if n == 8:
            vremena_dlya_gistogrammy.append(t)

    summa = 0
    for x in vse_vremena:
        summa += x
    mat_ozhidanie = summa / len(vse_vremena)
    mat_ozhidaniya.append(mat_ozhidanie)

    summa2 = 0
    for x in vse_vremena:
        summa2 += (x - mat_ozhidanie) ** 2
    sko = (summa2 / len(vse_vremena)) ** 0.5
    sko_vremena.append(sko)

    print("n =", n, "| мат. ожидание =", round(mat_ozhidanie, 6), "| СКО =", round(sko, 6))

# Ответ:
# Эмпирически, на базе экспериментов, я оценивал время работы программы.
# Для каждого n я запускал программу 10 раз.
# Математическое ожидание я считал как среднее время.
# СКО я считал как стандартное отклонение по этим 10 запускам.


# График

verh = []
niz = []

for i in range(len(razmery)):
    verh.append(mat_ozhidaniya[i] + 2 * sko_vremena[i])

    x = mat_ozhidaniya[i] - 2 * sko_vremena[i]
    if x < 0:
        x = 0
    niz.append(x)

plt.figure(figsize=(8, 5))
plt.plot(razmery, mat_ozhidaniya, marker='o', label='Мат. ожидание')
plt.fill_between(razmery, niz, verh, alpha=0.2, label='Трубка 2 СКО')
plt.xlabel("Количество вершин n")
plt.ylabel("Время (сек)")
plt.title("График времени работы")
plt.legend()
plt.grid(True)
plt.show()

# Ответ:
# Здесь построен график зависимости времени решения от размера входных данных n.
# Линия показывает математическое ожидание времени.
# Закрашенная область показывает трубку 2 СКО.
# По графику видно, что с ростом n время увеличивается.


# Гистограмма

plt.figure(figsize=(8, 5))
plt.hist(vremena_dlya_gistogrammy, bins=8, edgecolor='black')
plt.xlabel("Время (сек)")
plt.ylabel("Частота")
plt.title("Гистограмма времени для n = 8")
plt.grid(True)
plt.show()

# Ответ:
# Здесь построена гистограмма времени решения для выбранного n = 8.
# Я выбрал n = 8, потому что при меньших n время слишком маленькое,
# и разброс почти не виден.
# При n = 8 разброс уже заметен, но программа еще работает нормально.


# Проверка гипотезы

vremena_dlya_gistogrammy.sort()

summa = 0
for x in vremena_dlya_gistogrammy:
    summa += x
mat_ozhidanie_gist = summa / len(vremena_dlya_gistogrammy)

mediana = vremena_dlya_gistogrammy[len(vremena_dlya_gistogrammy) // 2]

print("ПРОВЕРКА ГИПОТЕЗЫ")
print("Мат. ожидание =", round(mat_ozhidanie_gist, 6))
print("Медиана =", round(mediana, 6))

if mat_ozhidanie_gist > mediana:
    print("Мат. ожидание больше медианы.")
    print("Значит есть правый хвост.")
    print("Гипотеза: распределение похоже на логнормальное.")
else:
    print("Мат. ожидание не больше медианы.")
    print("Логнормальность выражена слабо.")

# Ответ:
# В качестве гипотезы я взял логнормальное распределение времени.
# Простая проверка была такая я сравнил математическое ожидание и медиану.
# Если математическое ожидание больше медианы, значит есть правый хвост,
# а это похоже на логнормальное распределение.


# Ответ:
# Полученное время нельзя назвать хорошим.
# С ростом n время быстро увеличивается.
# Это видно по графику зависимости времени от n.
# Значит для больших n программа начинает работать заметно дольше.