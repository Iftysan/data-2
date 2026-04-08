import numpy as np
import pandas as pd

exam_data = {'name': ['Anastasia', 'Dima', 'katherine', 'emily', 'matthew', 'laura', 'kelvin', 'jonas'],
             'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8],
             'attempts': [1, 3, 2, 3, 2, 3, 1, 1, 2],
             'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'yes', 'no']}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']

df = pd.DataFrame(exam_data, index=labels)
print("Summmary of the basic information about this dataframe and its data: ")
print(df.info())