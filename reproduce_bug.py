import xarray as xr

xds1 = xr.Dataset(attrs={'a':'b'})
xds2 = xr.Dataset(attrs={'a':'c'})
print(f"Initial state: a1: {xds1.a}, a2: {xds2.a}")

xds3 = xr.merge([xds1, xds2], combine_attrs='override')
print(f"After merge: a1: {xds1.a}, a2: {xds2.a}, a3: {xds3.a}")

xds3.attrs['a'] = 'd'
print(f"After modifying xds3: a1: {xds1.a}, a2: {xds2.a}, a3: {xds3.a}")

print("Script completed successfully.")
