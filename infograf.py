import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data_btc = pd.read_csv('btc_k.csv', sep=';', encoding='utf8')
btc = []
btc_date = data_btc['Дата']

btc_date_dict = {}
for i in range(len(btc_date)):
    btc_date_dict[btc_date[i]] = i

for i in data_btc['Цена']:
    btc.append(float(i.replace('.', '').replace(',', '.')))
btc = pd.DataFrame(btc[::-1])

data_gold = pd.read_csv('gold.csv', sep=';', encoding='utf8')
gold = []
gold_date = []
for i in data_gold['Date']:
    gold_date.append(btc_date_dict[i])

for i in data_gold["Price"]:
    gold.append(float(i.replace('.', '').replace(',', '.')))
gold = pd.DataFrame(gold[::-1])

data_silv = pd.read_csv('silv.csv', sep=';', encoding='utf8')
silv = []
silv_date = []
for i in data_silv['Дата']:
    silv_date.append(btc_date_dict[i])

for i in data_silv["Цена"]:
    silv.append(float(i.replace('.', '').replace(',', '.')))
silv = pd.DataFrame(silv[::-1])

data_silv = pd.read_csv('silv.csv', sep=';', encoding='utf8')

data_petroleum = pd.read_csv('petroleum.csv', sep=';', encoding='utf8')
petroleum = []
petroleum_date = []
for i in data_petroleum['Дата']:
    petroleum_date.append(btc_date_dict[i])

for i in data_petroleum["Цена"]:
    petroleum.append(float(i.replace('.', '').replace(',', '.')))
petroleum = pd.DataFrame(petroleum[::-1])

data_gaz = pd.read_csv('gaz.csv', sep=';', encoding='utf8')
gaz = []
gaz_date = []
for i in data_gaz['Дата']:
    gaz_date.append(btc_date_dict[i])

for i in data_gaz["Цена"]:
    gaz.append(float(i.replace(',', '.')))
gaz = pd.DataFrame(gaz[::-1])

fig = plt.figure(figsize=(8, 8))

plt.subplot(2, 2, 1)
plt.plot(range(len(btc)), btc.values, label='BTC/USD', color='g')
plt.ylabel('BTC price, USD')
plt.twinx().plot(gold_date, gold.values, label='Gold/USD', color='y')
plt.xticks(range(0, 2501, 500), [btc_date[2792 - i][-4::] for i in range(0, 2501, 500)])
plt.ylabel('Gold price, USD*1000')

plt.subplot(2, 2, 2)
plt.plot(range(len(btc)), btc.values, color='g')
plt.ylabel('BTC price, USD')
plt.twinx().plot(silv_date, silv.values, label='Silver/USD', color='grey')
plt.xticks(range(0, 2501, 500), [btc_date[2792 - i][-4::] for i in range(0, 2501, 500)])
plt.ylabel('Silver price, USD')

plt.subplot(2, 2, 3)
plt.plot(range(len(btc)), btc.values, color='g')
plt.ylabel('BTC price, USD')
plt.twinx().plot(petroleum_date, petroleum.values, label='Petroleum/USD', color='black')
plt.xticks(range(0, 2501, 500), [btc_date[2792 - i][-4::] for i in range(0, 2501, 500)])
plt.ylabel('Petroleum price, USD')

plt.subplot(2, 2, 4)
plt.plot(range(len(btc)), btc.values, color='g')
plt.ylabel('BTC price, USD')
plt.twinx().plot(gaz_date, gaz.values, label='Gas/USD', color='blue')
plt.xticks(range(0, 2501, 500), [btc_date[2792 - i][-4::] for i in range(0, 2501, 500)])
plt.ylabel('Gas price, USD')
plt.xlabel('Year')

fig.legend()
plt.subplots_adjust(wspace=0.7)

fig.savefig('infografics.png')
