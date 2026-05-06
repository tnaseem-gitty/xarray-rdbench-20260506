import xarray as xr
import numpy as np

my_data = xr.DataArray(np.arange(1,10), dims="x")

# Option 1: take a center-justified rolling average
result1 = my_data.rolling(x=3, center=True).mean().values
print("Result 1 (built-in mean):", result1)

# Option 2: try to manually iterate, but the result is not centered
my_data_rolling = my_data.rolling(x=3, center=True)
result2 = [window.mean().values.item() for label, window in my_data_rolling]
print("Result 2 (manual iteration before fix):", result2)

# Option 3: manually iterate after the fix
result3 = [window.mean().values.item() for label, window in my_data.rolling(x=3, center=True)]
print("Result 3 (manual iteration after fix):", result3)

print("Script completed successfully, no errors.")
