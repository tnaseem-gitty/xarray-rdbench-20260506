import numpy as np
from xarray import DataArray

empty = np.zeros((2,2))
D1 = DataArray(empty, dims=['dim1', 'dim2'], coords={'dim1':['x', 'y'], 'dim2':['a', 'b']})
D2 = DataArray(empty, dims=['dim1', 'method'], coords={'dim1':['x', 'y'], 'method':['a', 'b']})

print("D1 (should work):")
print(D1.loc[dict(dim1='x', dim2='a')])

print("\nD2 (should not work):")
try:
    print(D2.loc[dict(dim1='x', method='a')])
except Exception as e:
    print(f"Error: {e}")

print("\nScript completed.")
