import xarray as xr

try:
    ds = xr.Dataset(coords={"a": ("x", [1, 2, 3]), "b": ("x", ['a', 'b', 'c'])})
    print("Dataset created successfully.")
    print(ds)

    result = ds.set_index(z=['a', 'b']).reset_index("z", drop=True)
    print("\nOperation completed successfully.")
    print(result)

except Exception as e:
    print(f"An error occurred: {str(e)}")

print("\nScript completed.")
