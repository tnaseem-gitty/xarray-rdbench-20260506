import xarray as xr
import numpy as np
import pydap.client

print("Using netcdf4 engine:")
ds_netcdf4 = xr.open_dataset("https://observations.ipsl.fr/thredds/dodsC/EUREC4A/PRODUCTS/testdata/netcdf_testfiles/test_NC_BYTE_neg.nc", engine="netcdf4")
print(ds_netcdf4)
print("Data type:", ds_netcdf4.test.dtype)
print("Sample values:", ds_netcdf4.test.values[:5])
print("Min value:", ds_netcdf4.test.min().values)
print("Max value:", ds_netcdf4.test.max().values)
print("Attributes:", ds_netcdf4.test.attrs)

print("\nUsing pydap engine:")
ds_pydap = xr.open_dataset("https://observations.ipsl.fr/thredds/dodsC/EUREC4A/PRODUCTS/testdata/netcdf_testfiles/test_NC_BYTE_neg.nc", engine="pydap")
print(ds_pydap)
print("Data type:", ds_pydap.test.dtype)
print("Sample values:", ds_pydap.test.values[:5])
print("Min value:", ds_pydap.test.min().values)
print("Max value:", ds_pydap.test.max().values)
print("Attributes:", ds_pydap.test.attrs)

print("\nPydap low-level information:")
pydap_ds = pydap.client.open_url("https://observations.ipsl.fr/thredds/dodsC/EUREC4A/PRODUCTS/testdata/netcdf_testfiles/test_NC_BYTE_neg.nc")
print("Pydap data type:", pydap_ds['test'].dtype)
print("Pydap attributes:", pydap_ds['test'].attributes)
print("Pydap data:", pydap_ds['test'][:5])

print("\nComparing values:")
print("Equal:", np.array_equal(ds_netcdf4.test.values, ds_pydap.test.values))
print("Absolute difference:", np.abs(ds_netcdf4.test.values - ds_pydap.test.values).sum())

print("\nScript completed successfully, no errors.")
