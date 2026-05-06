import xarray as xr
import numpy as np

# Test case 1: All values present
da1 = xr.DataArray([[1., 2, 3], [4, 5, 6]])
result1 = da1.sum(["dim_0", "dim_1"], min_count=1)
print("Test 1 - Sum result:", result1.values)
print("Test 1 - Expected result:", np.sum([[1., 2, 3], [4, 5, 6]]))

# Test case 2: Some NaN values
da2 = xr.DataArray([[1., np.nan, 3], [np.nan, 5, np.nan]])
result2 = da2.sum(["dim_0", "dim_1"], min_count=1)
print("Test 2 - Sum result:", result2.values)
print("Test 2 - Expected result:", np.nansum([[1., np.nan, 3], [np.nan, 5, np.nan]]))

print("Script completed.")
