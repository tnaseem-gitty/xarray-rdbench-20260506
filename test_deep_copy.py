import xarray as xr
import numpy as np

# Create a dataset with a string coordinate
ds = xr.Dataset(
    coords={'x': ['foo']},
    data_vars={'y': ('x', ['bar']), 'z': ('x', ['baz'])}
)

print("Original dataset:")
print(ds)

print("\nDeep copy of the dataset:")
ds_copy = ds.copy(deep=True)
print(ds_copy)

print("\nOriginal 'x' coordinate dtype:", ds.x.dtype)
print("Copied 'x' coordinate dtype:", ds_copy.x.dtype)

assert ds.x.dtype == ds_copy.x.dtype, "Deep copy changed the dtype of the 'x' coordinate"

print("\nTest passed: Deep copy preserved the dtype of the 'x' coordinate")
