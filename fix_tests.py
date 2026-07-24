import os
import glob
import re

tests_dir = '/home/rithikharavi/oan/odoo17/OAN_Registries/g2p_crop_registry/tests/'
test_files = glob.glob(os.path.join(tests_dir, 'test_*.py'))

for fpath in test_files:
    with open(fpath, 'r') as f:
        content = f.read()
    
    # Fix category_id variable reference
    content = content.replace('cls.category_id.id', 'cls.category.id')
    
    # Fix category field name to category_id
    content = content.replace("'category':", "'category_id':")
    
    # Remove 'code' from g2p.crop.category, g2p.crop, and g2p.crop.variety creates
    # Actually, it's easier to just remove any line with `'code': '...'` that follows a crop or category create.
    # But wait, it's safer to just do a regex replace for 'code': '...' if it's inside category, crop or variety.
    content = re.sub(r"(\s*)'code':\s*'[^']+',?\n", r"\n", content)
    
    with open(fpath, 'w') as f:
        f.write(content)
