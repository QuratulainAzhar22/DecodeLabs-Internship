import pandas as pd

iris = pd.read_csv("iris.csv")

print(iris.head())      # First 5 rows
print(iris.shape)       # Rows and columns
X = iris.iloc[:, :-1]
y = iris.iloc[:, -1]

split = int(0.8 * len(X))

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=3)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

correct = 0

for i in range(len(y_test)):
    if predictions[i] == y_test.iloc[i]:
        correct += 1

accuracy = correct / len(y_test) * 100

print("Accuracy:", accuracy, "%")

