import numpy as np
import xarray as xr

nz = 11
ds = xr.Dataset(
    data_vars={
        "y": ("z", np.random.rand(nz)),
        "lev": ("z", np.arange(nz) * 10),
    },
)
print(f"Original ds:\n{ds}")
print(f"Original ds['lev'].dims: {ds['lev'].dims}\n")

ds_swapped = ds.swap_dims(z='lev')
print(f"ds after swap_dims:\n{ds_swapped}")
print(f"ds['lev'].dims after swap_dims: {ds_swapped['lev'].dims}\n")

ds2 = (
    ds.swap_dims(z="lev")
    .rename_dims(lev="z")
    .reset_index("lev")
    .reset_coords()
)
print(f"ds2:\n{ds2}")
print(f"ds2['lev'].dims: {ds2['lev'].dims}\n")

ds2_swapped = ds2.swap_dims(z='lev')
print(f"ds2 after swap_dims:\n{ds2_swapped}")
print(f"ds2['lev'].dims after swap_dims: {ds2_swapped['lev'].dims}\n")

print(f"Original ds2 after applying swap_dims:\n{ds2}")
print(f"Original ds2['lev'].dims after applying swap_dims: {ds2['lev'].dims}")

if ds2['lev'].dims == ('z',):
    print("\nTest passed: Original dataset was not modified.")
else:
    print("\nTest failed: Original dataset was modified.")

print("\nScript completed successfully, no errors.")
