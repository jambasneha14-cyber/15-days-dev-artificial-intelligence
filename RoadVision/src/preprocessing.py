"""Decode, resize and scale both uploads and benchmark frames."""

from PIL import Image, ImageOps
import numpy as np
import cv2


def read(source):
    with Image.open(source) as im:
        if im.width * im.height > 16000000:
            raise ValueError("Choose an image below 16 megapixels.")
        return ImageOps.exif_transpose(im).convert("RGB")


def resize(im):
    return cv2.resize(
        np.asarray(im.convert("RGB")), (32, 32), interpolation=cv2.INTER_AREA
    )


def normalize(x):
    if x.shape[-3:] != (32, 32, 3) or x.dtype != np.uint8:
        raise ValueError("Expected RGB bytes at 32 × 32")
    return x.astype("float32") / 255
