import xarray
import numpy as np

ds = xarray.Dataset(
    coords={'x': ['foo'], 'y': ('x', ['bar'])},
    data_vars={'z': ('x', ['baz'])}
)

print("Original dataset:")
print(ds)
print("\nDataset copy:")
print(ds.copy())
print("\nDataset deep copy:")
print(ds.copy(deep=True))

print("\nOriginal DataArray:")
print(ds.z)
print("\nDataArray copy:")
print(ds.z.copy())
print("\nDataArray deep copy:")
print(ds.z.copy(deep=True))

print("\nScript completed successfully, no errors.")
