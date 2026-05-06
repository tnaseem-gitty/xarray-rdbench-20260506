import xarray as xr

da = xr.DataArray(1)
da.attrs['foo'] = 'bar'

result_default = xr.where(da==0, -1, da)
result_keep_attrs = xr.where(da==0, -1, da, keep_attrs=True)
result_no_attrs = xr.where(da==0, -1, da, keep_attrs=False)

print("Original DataArray attributes:", da.attrs)
print("Result DataArray attributes (default):", result_default.attrs)
print("Result DataArray attributes (keep_attrs=True):", result_keep_attrs.attrs)
print("Result DataArray attributes (keep_attrs=False):", result_no_attrs.attrs)

print("Script completed successfully, no errors.")
