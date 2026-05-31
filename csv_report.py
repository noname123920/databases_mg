import pandas as pd

df = pd.read_csv("wells.csv")

print("Все скважины из файла:")
print(df)
print()

print("Количество скважин по месторождениям:")
print(df.groupby("field")["name"].count())
print()

print("Средняя глубина по месторождениям:")
print(df.groupby("field")["depth"].mean())
