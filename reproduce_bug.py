import numpy as np
import xarray as xr

dta = xr.DataArray([1., 1., 1.])
wgt = xr.DataArray(np.array([1, 1, 0], dtype=np.bool_))

result = dta.weighted(wgt).mean()
print("Result:")
print(result)

print("\nExpected:")
print(xr.DataArray(1.))

print("\nSum of weights:")
print(xr.dot(dta.notnull(), wgt))

print("\nCorrected sum of weights:")
print(xr.dot(dta.notnull(), wgt * 1))

print("\nScript completed successfully, no errors.")
