# Models used on the K210

All three models are `.kmodel` files converted from floating-point networks for the
Kendryte K210 KPU. They are supplied on the SD card that comes with the Yahboom K210
AI camera module; they are not redistributed in this repository because their licence
belongs to the vendor.

| Model | Path on the SD card | Input | Output | Role |
|---|---|---|---|---|
| YOLOv2 face detector | `/sd/KPU/yolo_face_detect/face_detect_320x240.kmodel` | 320x240 RGB | bounding boxes + confidence | finds faces |
| 5-point landmark | `/sd/KPU/face_recognization/ld5.kmodel` | 64x64 face crop | 5 (x, y) points | eyes, nose, mouth corners |
| Feature extractor | `/sd/KPU/face_recognization/feature_extraction.kmodel` | aligned 64x64 face | 196 floats | face template |

## Detector parameters

```python
anchor = (1.889, 2.5245, 2.9465, 3.94056, 3.99987, 5.3658,
          5.155437, 6.92275, 6.718375, 9.01025)
det_kpu.init_yolo2(anchor, anchor_num=9, img_w=320, img_h=240,
                   net_w=320, net_h=240, layer_w=10, layer_h=8,
                   threshold=0.7, nms_value=0.2, classes=1)
```

The anchor values are the ones used by the course demo (`2.8_face_recog.py`); they
were tuned for faces that fill a large part of the frame.

## Alignment template

The five landmarks are mapped onto fixed points scaled from a 112-pixel template:

```python
dst_point = [(38.2946, 51.6963), (73.5318, 51.5014), (56.0252, 71.7366),
             (41.5493, 92.3655), (70.7299, 92.2041)]   # scaled to 64x64
```

## Matching threshold

`feature_compare` returns 0-100. The program accepts a match at **80.5**, the value
used by the course demo. Lower values accept more people but also accept the wrong
person; the number is a trade-off between false accepts and false rejects and should
be re-tuned if the model or the lighting changes.
