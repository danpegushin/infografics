import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import numpy as np
import math


def test_normality(data, name):
    """Проверка данных на нормальность с помощью различных тестов"""
    print(f"\nРезультаты тестов нормальности для {name}:")

    # Тест Шапиро-Уилка (лучший выбор для малых выборок, n < 50)
    stat, p = stats.shapiro(data)
    print(f"Тест Шапиро-Уилка: статистика={stat:.4f}, p-значение={p:.4e}")
    if p > 0.05:
        print("Данные выглядят нормально (не отвергаем нулевую гипотезу)")
    else:
        print("Данные не выглядят нормально (отвергаем нулевую гипотезу)")

    # Тест Д'Агостино-Пирсона (комбинирует тесты на асимметрию и эксцесс)
    stat, p = stats.normaltest(data)
    print(f"Тест Д'Агостино-Пирсона: статистика={stat:.4f}, p-значение={p:.4e}")
    if p > 0.05:
        print("Данные выглядят нормально (не отвергаем нулевую гипотезу)")
    else:
        print("Данные не выглядят нормально (отвергаем нулевую гипотезу)")

    # Тест Колмогорова-Смирнова
    stat, p = stats.kstest(data, 'norm', args=(np.mean(data), np.std(data, ddof=1)))
    print(f"Тест Колмогорова-Смирнова: статистика={stat:.4f}, p-значение={p:.4e}")
    if p > 0.05:
        print("Данные выглядят нормально (не отвергаем нулевую гипотезу)")
    else:
        print("Данные не выглядят нормально (отвергаем нулевую гипотезу)")


data_btc = pd.read_csv('btc_k.csv', sep=';', encoding='utf8')
btc = []
for i in data_btc['Цена']:
    btc.append(float(i.replace('.', '').replace(',', '.')))
btc = btc[::-1]
izm_btc = []
for i in range(len(btc) - 1):
    izm_btc.append(round((btc[i + 1] - btc[i]), 2))

data_gold = pd.read_csv('gold.csv', sep=';', encoding='utf8')
gold = []
for i in data_gold["Price"]:
    gold.append(float(i.replace(',', '')))
gold = gold[::-1]
izm_gold = []
for i in range(len(gold) - 1):
    izm_gold.append(round((gold[i + 1] - gold[i]), 2))

data_silv = pd.read_csv('silv.csv', sep=';', encoding='utf8')
silv = []
for i in data_silv["Цена"]:
    silv.append(float(i.replace('.', '').replace(',', '.')))
silv = silv[::-1]
izm_silv = []
for i in range(len(silv) - 1):
    izm_silv.append(round((silv[i + 1] - silv[i]), 2))

data_petroleum = pd.read_csv('petroleum.csv', sep=';', encoding='utf8')
petroleum = []
for i in data_petroleum["Цена"]:
    petroleum.append(float(i.replace('.', '').replace(',', '.')))
petroleum = petroleum[::-1]
izm_petroleum = []
for i in range(len(petroleum) - 1):
    izm_petroleum.append(round((petroleum[i + 1] - petroleum[i]), 2))

data_gaz = pd.read_csv('gaz.csv', sep=';', encoding='utf8')
gaz = []
for i in data_gaz["Цена"]:
    gaz.append(float(i.replace(',', '.')))
gaz = gaz[::-1]
izm_gaz = []
for i in range(len(gaz) - 1):
    izm_gaz.append(round((gaz[i + 1] - gaz[i]), 2))

# sns.displot(pd.DataFrame(izm_btc), kde=True)
# sns.displot(izm_gold, kde=True)
# sns.displot(izm_silv, kde=True)
# sns.displot(izm_petroleum, kde=True)
# sns.displot(izm_gaz, kde=True)


# plt.show()

# Определим численное соответствие НР
# btc
btc_date = data_btc['Дата']
btc_date_dict = {}
btc_date_date = []
for i in range(len(btc_date)):
    btc_date_date.append(i)
    btc_date_dict[btc_date[i]] = i
dict_btc = dict(list(zip(btc_date_date[1::], izm_btc)))

gold_date = []
for i in data_gold['Date']:
    gold_date.append(btc_date_dict[i])
dict_gold = dict(list(zip(gold_date[1::], izm_gold)))

silv_date = []
for i in data_silv['Дата']:
    silv_date.append(btc_date_dict[i])
dict_silv = dict(list(zip(silv_date[1::], izm_silv)))

petroleum_date = []
for i in data_petroleum['Дата']:
    petroleum_date.append(btc_date_dict[i])
dict_petroleum = dict(list(zip(petroleum_date[1::], izm_petroleum)))

gaz_date = []
for i in data_gaz['Дата']:
    gaz_date.append(btc_date_dict[i])
dict_gas = dict(list(zip(gaz_date[1::], izm_gaz)))

set_ = set(gaz_date[1::]) & set(petroleum_date[1::]) & set(silv_date[1::]) & set(gold_date[1::])

izm_btc_n = list(map(lambda x: x[1] / 1000, [(i, dict_btc[i]) for i in set_]))
izm_gold_n = list(map(lambda x: x[1], [(i, dict_gold[i]) for i in set_]))
izm_silv_n = list(map(lambda x: x[1], [(i, dict_silv[i]) for i in set_]))
izm_petroleum_n = list(map(lambda x: x[1], [(i, dict_petroleum[i]) for i in set_]))
izm_gas_n = list(map(lambda x: x[1], [(i, dict_gas[i]) for i in set_]))
izm_n = [izm_btc_n, izm_gold_n, izm_silv_n, izm_petroleum_n, izm_gas_n]
big_data = pd.DataFrame(izm_n, ['izm_btc', 'izm_gold', 'izm_silv', 'izm_petroleum', 'izm_gas'])

plt.subplot(2, 2, 1)
plt.scatter(big_data.loc['izm_btc'], big_data.loc['izm_gold'], color='g', alpha=0.5)
plt.xlabel('BTC price difference, USD*1000')
plt.ylabel('Gold price difference,\n USD*1000')
plt.text(3.0, -105, f'r={round(100 * big_data.loc['izm_btc'].corr(big_data.loc['izm_gold']), 3)}%')

plt.subplot(2, 2, 2)
plt.scatter(big_data.loc['izm_btc'], big_data.loc['izm_silv'], color='grey', alpha=0.5)
plt.ylabel('Silver price difference, USD')
plt.xlabel('BTC price difference, USD*1000')
plt.text(3.0, -2.3, f'r={round(100 * big_data.loc['izm_btc'].corr(big_data.loc['izm_silv']), 3)}%')

plt.subplot(2, 2, 3)
plt.scatter(big_data.loc['izm_btc'], big_data.loc['izm_petroleum'], color='black', alpha=0.5)
plt.xlabel('BTC price difference, USD*1000')
plt.ylabel('Petroleum price difference, USD')
plt.text(2.5, -14, f'r={round(100 * big_data.loc['izm_btc'].corr(big_data.loc['izm_petroleum']), 3)}%',
         bbox={"fill": False,
               "linestyle": "dotted",
               "linewidth": 2.0})

plt.subplot(2, 2, 4)
plt.scatter(big_data.loc['izm_btc'], big_data.loc['izm_gas'], color='b', alpha=0.5)
plt.xlabel('BTC price difference, USD*1000')
plt.ylabel('Gas price difference, USD')
plt.text(3, -1, f'r={round(100 * big_data.loc['izm_btc'].corr(big_data.loc['izm_gas']), 3)}%')

plt.subplots_adjust(wspace=0.5, hspace=0.4)

plt.show()
