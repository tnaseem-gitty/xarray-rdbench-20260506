import xarray as xr
import numpy as np

arr = xr.DataArray(
    np.arange(3),
    coords=[("x", [0, 1, 2])],
)
data = xr.Dataset({"a": arr, "b": arr})
print("Original data:")
print(data)

stacked = data.to_stacked_array('y', sample_dims=['x'])
print("\nStacked data:")
print(stacked)

try:
    unstacked = stacked.to_unstacked_dataset('y')
    print("\nUnstacked data:")
    print(unstacked)
    print("\nRoundtrip successful!")
except Exception as e:
    print(f"\nError during unstacking: {str(e)}")

print("\nScript completed.")
