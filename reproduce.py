import xarray as xr

good_indexed, bad_indexed = xr.DataArray([None]), xr.DataArray([None])

class HasValues(object):
    values = 5
    
good_indexed.loc[{'dim_0': 0}] = set()
bad_indexed.loc[{'dim_0': 0}] = HasValues()
print("good_indexed.values:", good_indexed.values)
print("bad_indexed.values:", bad_indexed.values)
# correct
# good_indexed.values => array([set()], dtype=object)

# incorrect
# bad_indexed.values => array([array(5)], dtype=object)
