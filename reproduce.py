import xarray as xr
import numpy as np

ds = xr.Dataset(coords={'a': np.array([0], dtype='i4')})
print(ds['a'].values.dtype == ds.stack(b=('a',))['a'].values.dtype)
