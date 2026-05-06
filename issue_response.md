Thank you for reporting this issue. We have investigated the problem and it appears that it has been resolved in more recent versions of xarray and/or numpy.

We attempted to reproduce the issue using the following versions:
- xarray version: 2022.12.1.dev10+g41fef6f1
- numpy version: 1.25.2

With these versions, we were unable to reproduce the dtype change you reported. Both single-element and multi-element arrays maintained their dtype (int32) after stacking.

Here's the code we used to test:

```python
import xarray as xr
import numpy as np

def test_stacking(arr):
    ds = xr.Dataset(coords={'a': arr})
    stacked = ds.stack(b=('a',))
    return ds['a'].dtype == stacked['a'].dtype

# Test with single-element array
print(test_stacking(np.array([0], dtype='i4')))  # True

# Test with multi-element array
print(test_stacking(np.array([0, 1, 2, 3], dtype='i4')))  # True
```

Both tests returned `True`, indicating that the dtype remained the same after stacking.

It seems that this issue has been resolved in the versions we tested. If you're still experiencing this problem, please update to the latest versions of xarray and numpy. If the issue persists after updating, please let us know, and provide information about your current versions and environment.

We'll keep this issue open for a short while to allow for any follow-up. If we don't hear back, we'll assume the problem has been resolved and close the issue. Thank you for your contribution to improving xarray!
