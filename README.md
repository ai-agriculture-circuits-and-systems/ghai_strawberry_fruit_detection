# GHAI Strawberry Fruit Detection Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue?logo=semver&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection)
[![GitHub stars](https://img.shields.io/github/stars/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=Stars&color=orange&labelColor=orange&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection)
[![GitHub forks](https://img.shields.io/github/forks/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=Forks&color=yellow&labelColor=yellow&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection)
[![GitHub watchers](https://img.shields.io/github/watchers/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=Watchers&color=cyan&labelColor=cyan&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection)
[![GitHub issues](https://img.shields.io/github/issues/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=Issues&color=red&labelColor=red&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=PRs&color=lime&labelColor=lime&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection/pulls)
[![GitHub contributors](https://img.shields.io/github/contributors/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=Contributors&color=purple&labelColor=purple&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection/graphs/contributors)
[![GitHub last commit](https://img.shields.io/github/last-commit/your-repo/ghai_strawberry_fruit_detection?style=flat&logo=github&label=Last%20Commit&color=gray&labelColor=gray&logoColor=white)](https://github.com/your-repo/ghai_strawberry_fruit_detection/commits)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.xxxxx-indigo?logo=doi&logoColor=white)](https://doi.org/10.5281/zenodo.xxxxx)

A comprehensive dataset of strawberry images for fruit detection and classification, collected and organized for computer vision and deep learning research in agricultural applications. This dataset follows the standardized dataset structure specification.

- **Project page**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip`
- **Dataset repository**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip`

## TL;DR

- **Task**: Object detection (with full-image bounding boxes for classification)
- **Modality**: RGB
- **Platform**: Ground/field
- **Real/Synthetic**: Real
- **Images**: 501 labeled images
- **Classes**: 1 (strawberry)
- **Resolution**: 1920×1080 pixels
- **Annotations**: Per-image CSV and JSON; COCO format available
- **License**: CC BY 4.0 (see LICENSE)
- **Citation**: See below

## Table of Contents

- [Download](#download)
- [Dataset Structure](#dataset-structure)
- [Sample Images](#sample-images)
- [Annotation Schema](#annotation-schema)
- [Stats and Splits](#stats-and-splits)
- [Quick Start](#quick-start)
- [Evaluation and Baselines](#evaluation-and-baselines)
- [Datasheet (Data Card)](#datasheet-data-card)
- [Known Issues and Caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download

- **Original dataset**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip`
- **This repository**: Hosts structure and conversion scripts only; place the downloaded folders under this directory.
- **Local license file**: See `LICENSE` (CC BY 4.0).

## Dataset Structure

This dataset follows the standardized dataset structure specification:

```
ghai_strawberry_fruit_detection/
├── strawberries/                      # Category directory
│   ├── csv/                          # CSV annotations per image
│   ├── json/                         # JSON annotations per image
│   ├── images/                       # JPEG images
│   ├── labelmap.json                # Label mapping
│   └── sets/                         # Dataset splits
│       ├── train.txt
│       ├── val.txt
│       ├── test.txt
│       ├── all.txt
│       └── train_val.txt
├── annotations/                      # COCO format JSON (generated)
│   ├── strawberries_instances_train.json
│   ├── strawberries_instances_val.json
│   └── strawberries_instances_test.json
├── scripts/
│   ├── convert_to_coco.py           # Convert CSV to COCO format
│   └── prepare_dataset.py           # Dataset preparation script
├── LICENSE
├── README.md
└── requirements.txt
```

- Splits: `strawberries/sets/train.txt`, `strawberries/sets/val.txt`, `strawberries/sets/test.txt` (and also `all.txt`, `train_val.txt`) list image basenames (no extension). If missing, all images are used.

## Sample Images

Below are example images from this dataset. Paths are relative to this README location.

<table>
  <tr>
    <th>Category</th>
    <th>Sample</th>
  </tr>
  <tr>
    <td><strong>Strawberry</strong></td>
    <td>
      <img src="strawberries/images/axisag_2023_04_30_12_24_51_370196_events_036c6da_oak1_rgb_14817.jpg" alt="Strawberry fruit detection" width="260"/>
      <div align="center"><code>strawberries/images/axisag_2023_04_30_12_24_51_370196_events_036c6da_oak1_rgb_14817.jpg</code></div>
    </td>
  </tr>
</table>

## Annotation Schema

- **CSV per-image schemas** (stored under `strawberries/csv/` folder):
  - Columns include `item, x, y, width, height, label` (bounding boxes in absolute pixel coordinates).
  - For classification tasks, each image has a full-image bounding box `[0, 0, image_width, image_height]` with the category label.
  
- **JSON per-image schemas** (stored under `strawberries/json/` folder):
  - Each image has a corresponding JSON file with COCO-style format
  - Bounding boxes: `[x, y, width, height]` in absolute pixel coordinates
  
- **COCO-style** (generated):
```json
{
  "info": {"year": 2023, "version": "1.0.0", "description": "GHAI Strawberry Fruit Detection strawberries train split", "url": "https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip"},
  "images": [{"id": 1, "file_name": "strawberries/images/axisag_2023_04_30_12_24_51_370196_events_036c6da_oak1_rgb_14817.jpg", "width": 1920, "height": 1080}],
  "categories": [{"id": 1, "name": "strawberry", "supercategory": "fruit"}],
  "annotations": [{"id": 1, "image_id": 1, "category_id": 1, "bbox": [0, 0, 1920, 1080], "area": 2073600, "iscrowd": 0}]
}
```

- **Label maps**: `strawberries/labelmap.json` defines the category mapping:
```json
[
  {"object_id": 0, "label_id": 0, "keyboard_shortcut": "0", "object_name": "background"},
  {"object_id": 1, "label_id": 1, "keyboard_shortcut": "1", "object_name": "strawberry"}
]
```

## Stats and Splits

**Dataset Statistics**:
- Total images: 501
- Categories: 1 (strawberry)

**Split statistics**:

| Split | Images |
|-------|--------|
| Train | 350 |
| Val   | 75  |
| Test  | 76  |
| Total | 501 |

- Splits provided via `strawberries/sets/*.txt`. You may define your own splits by editing those files.

## Quick Start

### Using COCO API

```python
from pycocotools.coco import COCO
import json

# Load COCO annotations
coco = COCO('annotations/strawberries_instances_train.json')

# Get all image IDs
img_ids = coco.getImgIds()

# Get annotations for first image
ann_ids = coco.getAnnIds(imgIds=img_ids[0])
anns = coco.loadAnns(ann_ids)

# Load image info
img_info = coco.loadImgs(img_ids[0])[0]
print(f"Image: {img_info['file_name']}")
print(f"Size: {img_info['width']}x{img_info['height']}")
```

### Converting to COCO format

If you need to regenerate COCO annotations from CSV files:

```bash
python scripts/convert_to_coco.py --root . --out annotations \
    --categories strawberries --splits train val test
```

### Dependencies

**Required**:
- `Pillow>=9.5` (for image processing)

**Optional**:
- `pycocotools>=2.0.7` (for COCO API)

Install with:
```bash
pip install -r requirements.txt
```

## Evaluation and Baselines

- **Primary metric**: mAP@[.50:.95] for detection tasks
- **Classification metric**: Accuracy for classification tasks (using full-image bounding boxes)
- **Baseline results**: (to be added)

## Datasheet (Data Card)

### Motivation

This dataset was created to support research in strawberry fruit detection and classification for agricultural applications, including precision agriculture, automated harvesting systems, and crop monitoring.

### Composition

- **Image type**: RGB images of strawberry plants and fruits
- **Categories**: 1 main category (strawberry)
- **Annotation type**: Full-image bounding boxes for classification tasks
- **Image format**: JPEG
- **Resolution**: 1920×1080 pixels

### Collection process

- **Source**: Agricultural field data collection
- **Annotation tool**: Custom script (COCO format)
- **Validation**: Manual validation of images and annotations
- **ID Generation**: Random number generation for unique identification

### Preprocessing

- Images are stored in JPEG format
- Annotations are provided in both CSV and JSON formats
- COCO format annotations are generated from CSV files using the provided conversion script

### Distribution

- Dataset is distributed under CC BY 4.0 license
- Dataset available via Amazon S3: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip`
- This repository provides standardized structure and conversion scripts

### Maintenance

- Dataset structure has been standardized according to the dataset structure specification
- COCO format annotations are generated from CSV files using the provided conversion script
- This dataset is maintained as part of the GHAI dataset collection

## Known Issues and Caveats

- **Full-image bounding boxes**: This dataset uses full-image bounding boxes `[0, 0, width, height]` for classification tasks rather than individual fruit detection boxes.
- **File naming**: Image files follow a consistent naming pattern: `axisag_YYYY_MM_DD_HH_MM_SS_XXXXXX_events_XXXXXX_oak1_rgb_XXXXX.jpg`
- **Coordinate system**: Bounding boxes use absolute pixel coordinates with origin at top-left corner `[x, y, width, height]`

## License

This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

Check the original dataset terms and cite appropriately.

See `LICENSE` file for full license text.

## Citation

If you use this dataset, please cite:

```bibtex
@dataset{ghai_strawberry_fruit_detection,
  title={GHAI Strawberry Fruit Detection Dataset},
  author={GHAI},
  year={2023},
  url={https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip},
  license={CC BY 4.0}
}
```

## Changelog

- **V1.0.0** (2025): Initial standardized structure and COCO conversion utility

## Contact

- **Maintainers**: GHAI Dataset Collection
- **Original authors**: GHAI
- **Source**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/strawberry_annotated.zip`
