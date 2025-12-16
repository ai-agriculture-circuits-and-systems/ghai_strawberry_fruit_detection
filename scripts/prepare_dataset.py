#!/usr/bin/env python3
"""
Prepare dataset: Generate CSV files from JSON and create dataset splits.
"""

import os
import json
import csv
import random
from pathlib import Path

def json_to_csv(json_path, csv_path, labelmap):
    """Convert JSON annotation to CSV format."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create mapping from category name to label_id
    name_to_id = {item['object_name']: item['label_id'] for item in labelmap}
    
    # Get annotations
    annotations = data.get('annotations', [])
    categories = {cat['id']: cat['name'] for cat in data.get('categories', [])}
    
    # Write CSV file
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['#item', 'x', 'y', 'width', 'height', 'label'])
        
        for idx, ann in enumerate(annotations):
            bbox = ann['bbox']  # [x, y, width, height]
            category_name = categories.get(ann['category_id'], 'strawberry')
            label_id = name_to_id.get(category_name, 1)
            
            writer.writerow([
                idx,
                bbox[0],
                bbox[1],
                bbox[2],
                bbox[3],
                label_id
            ])

def create_splits(json_dir, sets_dir, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15, seed=42):
    """Create dataset splits."""
    random.seed(seed)
    
    # Get all image stems (without extension)
    json_files = list(Path(json_dir).glob('*.json'))
    image_stems = sorted([f.stem for f in json_files])
    
    # Shuffle
    random.shuffle(image_stems)
    
    # Calculate split sizes
    total = len(image_stems)
    train_size = int(total * train_ratio)
    val_size = int(total * val_ratio)
    
    # Split
    train_stems = image_stems[:train_size]
    val_stems = image_stems[train_size:train_size + val_size]
    test_stems = image_stems[train_size + val_size:]
    
    # Write split files
    os.makedirs(sets_dir, exist_ok=True)
    
    with open(os.path.join(sets_dir, 'train.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(train_stems) + '\n')
    
    with open(os.path.join(sets_dir, 'val.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(val_stems) + '\n')
    
    with open(os.path.join(sets_dir, 'test.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(test_stems) + '\n')
    
    with open(os.path.join(sets_dir, 'all.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(image_stems) + '\n')
    
    with open(os.path.join(sets_dir, 'train_val.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(train_stems + val_stems) + '\n')
    
    print(f"Created splits: train={len(train_stems)}, val={len(val_stems)}, test={len(test_stems)}")

def main():
    root = Path(__file__).parent.parent
    category = 'strawberries'
    
    json_dir = root / category / 'json'
    csv_dir = root / category / 'csv'
    sets_dir = root / category / 'sets'
    labelmap_path = root / category / 'labelmap.json'
    
    # Load labelmap
    with open(labelmap_path, 'r', encoding='utf-8') as f:
        labelmap = json.load(f)
    
    # Create CSV directory
    os.makedirs(csv_dir, exist_ok=True)
    
    # Convert JSON to CSV
    json_files = list(json_dir.glob('*.json'))
    print(f"Converting {len(json_files)} JSON files to CSV...")
    
    for json_file in json_files:
        csv_file = csv_dir / f"{json_file.stem}.csv"
        json_to_csv(json_file, csv_file, labelmap)
    
    print(f"Generated {len(json_files)} CSV files")
    
    # Create splits
    print("Creating dataset splits...")
    create_splits(json_dir, sets_dir)
    print("Done!")

if __name__ == '__main__':
    main()

