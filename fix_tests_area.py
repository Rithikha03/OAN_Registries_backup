import os
import glob

tests_dir = '/home/rithikharavi/oan/odoo17/OAN_Registries/g2p_crop_registry/tests/'
test_files = glob.glob(os.path.join(tests_dir, 'test_*.py'))

for fpath in test_files:
    with open(fpath, 'r') as f:
        content = f.read()
    
    # Fix the plan area test
    content = content.replace(
        "plan.crop_planned_area = 15.0\n        res = plan._onchange_crop_planned_area()",
        "self.crop_registry.annual_line_ids |= plan\n        plan.crop_planned_area = 15.0\n        res = plan._onchange_crop_planned_area()"
    )
    content = content.replace(
        "plan.crop_planned_area = 15.0\n        res = plan._onchange_crop_planned_area()",
        "self.crop_registry.biennial_line_ids |= plan\n        plan.crop_planned_area = 15.0\n        res = plan._onchange_crop_planned_area()"
    )
    content = content.replace(
        "plan.crop_planned_area = 15.0\n        res = plan._onchange_crop_planned_area()",
        "self.crop_registry.perennial_line_ids |= plan\n        plan.crop_planned_area = 15.0\n        res = plan._onchange_crop_planned_area()"
    )

    # Fix the actual area test
    content = content.replace(
        "actual.actual_crop_area = 15.0\n        res = actual._onchange_actual_crop_area()",
        "self.crop_registry.actual_annual_line_ids |= actual\n        actual.actual_crop_area = 15.0\n        res = actual._onchange_actual_crop_area()"
    )

    with open(fpath, 'w') as f:
        f.write(content)
