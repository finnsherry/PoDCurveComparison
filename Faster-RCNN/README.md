# Faster R-CNN crack detector
This directory contains the crack detector whose detection results are
analysed in the paper (see the [README](../README.md) in the root directory).
It is a Faster R-CNN with a ResNeXt-101 (64x4d) backbone and a Feature Pyramid
Network, implemented in [MMDetection](https://github.com/open-mmlab/mmdetection)
and trained on the [Cracks in Steel Bridges (CSB) dataset](https://doi.org/10.4121/6162a9b6-2a20-4600-8207-e9dcd53a264a).

## Contents
- `config.py`: MMDetection configuration of the model, the data pipeline, and
  the training schedule. Notes:
  - Training starts from the COCO pretrained Faster R-CNN weights provided by
    OpenMMLab, which are downloaded automatically.
  - The top-level `train_pipeline` and `test_pipeline` variables are not used.
    The data loaders define their own pipelines, which resize images to 1500
    pixels.
  - The only data augmentation during training is random horizontal flipping.
- `best_coco_bbox_mAP_epoch_27.pth`: Trained weights (411 MB), with a bounding
  box mAP of 0.385 on the validation set. Because of its size, it is hosted on
  Zenodo: [10.5281/zenodo.24753631](https://doi.org/10.5281/zenodo.24753631).
  Download it and place it in this directory (md5:
  `2c332c59b470e3b57401e58091e6edf4`).

## Data
The model was trained and evaluated on bicubic-downsampled images from the
[CSB dataset](https://doi.org/10.4121/6162a9b6-2a20-4600-8207-e9dcd53a264a),
with annotations in COCO format. These are not included in this repository.
`config.py` expects them in the following layout, relative to this directory:
```
data/bicubic_downsample_1500/
├── train_bicubic_1500.json
├── train_bicubic_1500/
├── val_bicubic_1500.json
├── val_bicubic_1500/
├── test_bicubic_1500.json
└── test_bicubic_1500/
```

## Reproducing
The trained model was checked to load and run inference using:
- `python 3.8.20`
- `torch 2.2.2+cu121`
- `torchvision 0.17.2+cu121`
- `mmdet 3.3.0`
- `mmcv 2.1.0`
- `mmengine 0.10.7`
- `numpy 1.24.4`
- `opencv-python 4.12.0`

The model was trained on one NVIDIA A100-SXM4-40GB using:
- `python 3.10.6`
- `torch 2.0.1+cu117`
- `torchvision 0.15.2+cu117`
- `mmdet 3.3.0`
- `mmengine 0.10.3`
- `opencv-python 4.7.0`
