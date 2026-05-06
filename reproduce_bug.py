import xarray as xr
import numpy as np

print(f"xarray version: {xr.__version__}")
print(f"numpy version: {np.__version__}")

def test_stacking(arr):
    ds = xr.Dataset(coords={'a': arr})
    
    print(f"\nOriginal coordinate (shape {arr.shape}):")
    print("Shape:", ds['a'].shape)
    print("Dtype:", ds['a'].dtype)
    print("Values:", ds['a'].values)
    
    stacked = ds.stack(b=('a',))
    
    print(f"\nStacked coordinate (shape {arr.shape}):")
    print("Shape:", stacked['a'].shape)
    print("Dtype:", stacked['a'].dtype)
    print("Values:", stacked['a'].values)
    
    result = ds['a'].dtype == stacked['a'].dtype
    print(f"\nDtypes are the same: {result}")

# Test with single-element array
test_stacking(np.array([0], dtype='i4'))

# Test with multi-element array
test_stacking(np.array([0, 1, 2, 3], dtype='i4'))

print("\nScript completed successfully, no errors.")
