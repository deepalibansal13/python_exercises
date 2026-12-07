import seaborn as sb
import pandas as pd
import matplotlib.pyplot as pt

df = pd.read_csv('data.csv')
sb.scatterplot(x=df['Date'], y=df['Sales'], data=df)
pt.title("Sales data against Date")
pt.show()

sb.lineplot(x=df['Date'], y=df['Sales'], data=df)
pt.title("Sales data against Date")
pt.show()

sb.barplot(x=df['Product'], y=df['Sales'], data=df)
pt.title("Sales data against Date")
pt.show()

sb.boxplot(x=df['Product'], y=df['Sales'], data=df)
pt.show()

sb.pairplot(df)
pt.show()

corr = df[['Sales','Value']].corr()
print(corr)
sb.heatmap(corr , annot=True, cmap='coolwarm')
pt.show()


sb.barplot(x=df['Product'], y=df['Sales'], data=df, estimator=sum)
pt.show()