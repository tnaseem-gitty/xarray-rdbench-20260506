import xarray as xr

ds = xr.Dataset({'a': 0})
da = xr.DataArray(1, name='b')

print("Merging with xr.merge():")
expected = xr.merge([ds, da])
print("xr.merge() successful")

print("\nMerging with ds.merge():")
try:
    actual = ds.merge(da)
    print("ds.merge() successful")
except Exception as e:
    print(f"Error: {type(e).__name__} - {str(e)}")

print("\nScript completed successfully.")
