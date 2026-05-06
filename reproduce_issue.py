import xarray as xr

# Load the dataset
ds = xr.tutorial.load_dataset("air_temperature")

# Apply xr.where with keep_attrs=True
result = xr.where(True, ds.air, ds.air, keep_attrs=True)

# Print the time attributes
print("Time attributes after xr.where:")
print(result.time.attrs)

# Print the original time attributes for comparison
print("\nOriginal time attributes:")
print(ds.time.attrs)

print("\nScript completed successfully.")
