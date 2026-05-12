import json

file_path = r"d:\Do_An\Thuc_hanh_2\heartdisease-eda-prediction.ipynb"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# The markdown cell for explanation
for cell in data.get('cells', []):
    if cell.get('cell_type') == 'markdown':
        if len(cell.get('source', [])) > 1 and "oversampling" in cell['source'][1]:
            cell['source'][1] = cell['source'][1].replace("oversampling", "undersampling")

# The code cells for train and val data
for cell in data.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', [])
        if len(source) > 4:
            if "class_1.sample(len(class_0)" in source[3] and "train_df = pd.concat" in source[4]:
                source[3] = "class_0 = class_0.sample(len(class_1),replace=False)\n"
            elif "class_1.sample(len(class_0)" in source[3] and "val_df = pd.concat" in source[4]:
                source[3] = "class_0 = class_0.sample(len(class_1),replace=False)\n"

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=1)

print("Updated notebook successfully!")
