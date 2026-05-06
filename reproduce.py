import xarray as xr

ds = xr.Dataset(
    coords={'x': ['foo'], 'y': ('x', ['bar'])},
    data_vars={'z': ('x', ['baz'])}
)

print(ds)

print(ds.copy())

print(ds.copy(deep=True))

print(ds.z)

print(ds.z.copy())

print(ds.z.copy(deep=True))
