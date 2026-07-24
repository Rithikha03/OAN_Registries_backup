import os
import glob

tests_dir = '/home/rithikharavi/oan/odoo17/OAN_Registries/g2p_crop_registry/tests/'
test_files = glob.glob(os.path.join(tests_dir, 'test_*.py'))

for fpath in test_files:
    with open(fpath, 'r') as f:
        content = f.read()
    
    # Restore region, zone, woreda, kebele
    content = content.replace(
        "cls.env['g2p.region'].create({'name': 'Test Region'})",
        "cls.env['g2p.region'].create({'name': 'Test Region', 'code': 'R1'})"
    )
    content = content.replace(
        "cls.env['g2p.zone'].create({'name': 'Test Zone', 'region': cls.region.id})",
        "cls.env['g2p.zone'].create({'name': 'Test Zone', 'code': 'Z1', 'region': cls.region.id})"
    )
    content = content.replace(
        "cls.env['g2p.woreda'].create({'name': 'Test Woreda', 'zone': cls.zone.id})",
        "cls.env['g2p.woreda'].create({'name': 'Test Woreda', 'code': 'W1', 'zone': cls.zone.id})"
    )
    content = content.replace(
        "cls.env['g2p.kebele'].create({'name': 'Test Kebele', 'woreda': cls.woreda.id})",
        "cls.env['g2p.kebele'].create({'name': 'Test Kebele', 'code': 'K1', 'woreda': cls.woreda.id})"
    )
    
    # Restore crop and variety codes. We just add it to the variety creation.
    # For crop, it might be WH1, MZ1, etc. but we can just use generic C1, V1 if needed, or parse.
    # Actually, if we just look for name: 'Winter Wheat', we can insert 'code': 'WW1'
    if "name': 'Winter Wheat'," in content:
        content = content.replace("'name': 'Winter Wheat',", "'name': 'Winter Wheat',\n            'code': 'WW1',")
    if "name': 'Wheat'," in content:
        content = content.replace("'name': 'Wheat',", "'name': 'Wheat',\n            'code': 'WH1',")
    if "name': 'Maize'," in content:
        content = content.replace("'name': 'Maize',", "'name': 'Maize',\n            'code': 'MZ1',")
    
    if "name': 'Apple'," in content:
        content = content.replace("'name': 'Apple',", "'name': 'Apple',\n            'code': 'AP1',")
    if "name': 'Red Apple'," in content:
        content = content.replace("'name': 'Red Apple',", "'name': 'Red Apple',\n            'code': 'RA1',")
    if "name': 'Mango'," in content:
        content = content.replace("'name': 'Mango',", "'name': 'Mango',\n            'code': 'MG1',")
        
    if "name': 'Onion'," in content:
        content = content.replace("'name': 'Onion',", "'name': 'Onion',\n            'code': 'ON1',")
    if "name': 'Red Onion'," in content:
        content = content.replace("'name': 'Red Onion',", "'name': 'Red Onion',\n            'code': 'RO1',")
    if "name': 'Garlic'," in content:
        content = content.replace("'name': 'Garlic',", "'name': 'Garlic',\n            'code': 'GA1',")

    with open(fpath, 'w') as f:
        f.write(content)
