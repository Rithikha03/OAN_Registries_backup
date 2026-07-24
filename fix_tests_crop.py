import os
import glob

tests_dir = '/home/rithikharavi/oan/odoo17/OAN_Registries/g2p_crop_registry/tests/'
test_files = glob.glob(os.path.join(tests_dir, 'test_*.py'))

for fpath in test_files:
    with open(fpath, 'r') as f:
        content = f.read()
    
    # We added 'code': 'WH1' etc to crops when we restored. We should remove them.
    # The restores we did:
    if "'name': 'Wheat',\n            'code': 'WH1'," in content:
        content = content.replace("'name': 'Wheat',\n            'code': 'WH1',", "'name': 'Wheat',")
    if "'name': 'Maize',\n            'code': 'MZ1'," in content:
        content = content.replace("'name': 'Maize',\n            'code': 'MZ1',", "'name': 'Maize',")
    
    if "'name': 'Apple',\n            'code': 'AP1'," in content:
        content = content.replace("'name': 'Apple',\n            'code': 'AP1',", "'name': 'Apple',")
    
    if "'name': 'Onion',\n            'code': 'ON1'," in content:
        content = content.replace("'name': 'Onion',\n            'code': 'ON1',", "'name': 'Onion',")
        
    with open(fpath, 'w') as f:
        f.write(content)
