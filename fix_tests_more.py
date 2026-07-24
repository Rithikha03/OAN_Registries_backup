import os
import glob
import re

# 1. Fix crop_registry.py
crop_registry_file = '/home/rithikharavi/oan/odoo17/OAN_Registries/g2p_crop_registry/model/crop_registry.py'
with open(crop_registry_file, 'r') as f:
    content = f.read()

content = content.replace('crop_name.category', 'crop_name.category_id')

with open(crop_registry_file, 'w') as f:
    f.write(content)

# 2. Fix self.category_id.id in tests
tests_dir = '/home/rithikharavi/oan/odoo17/OAN_Registries/g2p_crop_registry/tests/'
test_files = glob.glob(os.path.join(tests_dir, 'test_*.py'))

for fpath in test_files:
    with open(fpath, 'r') as f:
        content = f.read()
    
    content = content.replace('self.category_id.id', 'self.category.id')
    
    with open(fpath, 'w') as f:
        f.write(content)

