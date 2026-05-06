import xarray as xr

def test_where(cond, x, y, keep_attrs=True):
    try:
        result = xr.where(cond, x, y, keep_attrs=keep_attrs)
        print(f"Test passed: xr.where({cond}, {x}, {y}, keep_attrs={keep_attrs})")
        print("Result:", result)
    except Exception as e:
        print(f"Test failed: xr.where({cond}, {x}, {y}, keep_attrs={keep_attrs})")
        print("Error:", str(e))

# Original test case
test_where(xr.DataArray([1, 2, 3]) > 0, 1, 0)

# New test case with scalar x
test_where(xr.DataArray([True, False]), 1, xr.DataArray([0, 0]))

print("Script completed.")
