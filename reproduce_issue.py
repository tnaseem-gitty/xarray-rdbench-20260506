import xarray as xr
da = xr.DataArray([0, 0], dims="x", attrs={'units':'K'})
out = da.quantile(.9, dim='x', keep_attrs=True)
print(out.attrs)
print("Expected output: OrderedDict([('units', 'K')])")
print("Script completed successfully, no errors.")
