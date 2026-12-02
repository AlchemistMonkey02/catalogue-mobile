import os
import shutil

BASE_DIR = r"c:\Users\DELL\Desktop\catlouge builder\sample_sheets"
CLIENT_DIR = r"c:\Users\DELL\Desktop\catlouge builder\ecommerce-product-catalog-main\client\public\sample_sheets"

DATABANK_DIR = os.path.join(BASE_DIR, "databank")
PRODUCT_DIR = os.path.join(BASE_DIR, "product")

os.makedirs(DATABANK_DIR, exist_ok=True)
os.makedirs(PRODUCT_DIR, exist_ok=True)

# Also ensure in client/public/sample_sheets
CLIENT_DATABANK_DIR = os.path.join(CLIENT_DIR, "databank")
CLIENT_PRODUCT_DIR = os.path.join(CLIENT_DIR, "product")
os.makedirs(CLIENT_DATABANK_DIR, exist_ok=True)
os.makedirs(CLIENT_PRODUCT_DIR, exist_ok=True)

# 1. First, copy all sheets from databank_sheets/ if exists into databank/
old_db_sub = os.path.join(BASE_DIR, "databank_sheets")
if os.path.isdir(old_db_sub):
    for f in os.listdir(old_db_sub):
        src = os.path.join(old_db_sub, f)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(DATABANK_DIR, f))
            shutil.copy2(src, os.path.join(CLIENT_DATABANK_DIR, f))

# 2. Copy all sheets from product_catalogue_sheets/ if exists into product/
old_prod_sub = os.path.join(BASE_DIR, "product_catalogue_sheets")
if os.path.isdir(old_prod_sub):
    for f in os.listdir(old_prod_sub):
        src = os.path.join(old_prod_sub, f)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(PRODUCT_DIR, f))
            shutil.copy2(src, os.path.join(CLIENT_PRODUCT_DIR, f))

# 3. For every loose CSV file in root BASE_DIR:
# If databank in name -> move into databank/
# Else -> move into product/
for item in os.listdir(BASE_DIR):
    item_path = os.path.join(BASE_DIR, item)
    if os.path.isfile(item_path) and item.endswith(".csv"):
        is_databank = "databank" in item.lower()
        if is_databank:
            shutil.copy2(item_path, os.path.join(DATABANK_DIR, item))
            shutil.copy2(item_path, os.path.join(CLIENT_DATABANK_DIR, item))
            os.remove(item_path)
            print(f"Moved to databank/: {item}")
        else:
            shutil.copy2(item_path, os.path.join(PRODUCT_DIR, item))
            shutil.copy2(item_path, os.path.join(CLIENT_PRODUCT_DIR, item))
            os.remove(item_path)
            print(f"Moved to product/: {item}")

# Clean up older temporary subfolders in BASE_DIR if they exist
for old_dir in [old_db_sub, old_prod_sub]:
    if os.path.isdir(old_dir):
        shutil.rmtree(old_dir)
        print(f"Cleaned up redundant directory: {old_dir}")

# In client public, ensure databank/ and product/ are populated
for item in os.listdir(DATABANK_DIR):
    shutil.copy2(os.path.join(DATABANK_DIR, item), os.path.join(CLIENT_DATABANK_DIR, item))
    # Also maintain in root CLIENT_DIR for backward compatibility
    shutil.copy2(os.path.join(DATABANK_DIR, item), os.path.join(CLIENT_DIR, item))

for item in os.listdir(PRODUCT_DIR):
    shutil.copy2(os.path.join(PRODUCT_DIR, item), os.path.join(CLIENT_PRODUCT_DIR, item))
    # Also maintain in root CLIENT_DIR for backward compatibility
    shutil.copy2(os.path.join(PRODUCT_DIR, item), os.path.join(CLIENT_DIR, item))

print("\nSuccessfully organized: All databank sheets are in databank/ folder, all product sheets are in product/ folder!")
