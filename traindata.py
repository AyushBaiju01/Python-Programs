import pandas as pd

data = {'X': list(range(1, 11)),'Y': [2 * x for x in range(1, 11)]}

df = pd.DataFrame(data)
df.to_csv('training_data.csv', index=False)
print("training_data.csv created.")

import pandas as pd

X = list(range(1, 11))
Y = [x**2 + 2*x for x in X]  # Quadratic relation

data = pd.DataFrame({'X': X, 'Y': Y})
data.to_csv('training_data1.csv', index=False)
print("training_data1.csv created!")