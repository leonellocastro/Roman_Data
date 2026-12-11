from astroquery.mast import MastMissions

cgi = MastMissions(mission="roman_cgi")

# 1. Pull all Program 1100 commissioning observations
obs_table = cgi.query_criteria(program=1100, limit=50000, select_cols=["program", "target_name", "fileSetName", "ArchiveFileID"])

# 2. Check for unmasked, non-'N/A' target names without string truncation
has_target = (~obs_table["target_name"].mask) & (obs_table["target_name"] != "N/A")
science_obs = obs_table[has_target]
print(f"Named target observations: {len(science_obs)}")

# 3. Get data products for the first observation and inspect its columns
target_row = science_obs[0] if len(science_obs) > 0 else obs_table[0]
products = cgi.get_product_list(target_row)

print("Product columns:", products.colnames)
print(products)

# 4. Download the products locally to ./mastDownload
manifest = cgi.download_products(products[:2])
print(manifest)