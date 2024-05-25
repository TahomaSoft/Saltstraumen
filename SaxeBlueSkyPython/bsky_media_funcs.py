'''
Functions

'''

import os
import tempfile
import shutil
from PIL import Image # PIL is Pillow
from pgmagick import gminfo
from pgmagick import Image as pg_Image
import cv2 as cv


def imageMetadataRemove(orig_imagefilename):
    with Image.open(orig_imagefilename) as oim:
        img_fmt = oim.format
        # next 3 lines strip exif
        data = list(oim.getdata())
        image_without_exif = Image.new(oim.mode, oim.size)
        image_without_exif.putdata(data)

        with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as no_exif_image_fname:
            image_without_exif.save(no_exif_image_fname, format=img_fmt)

        return no_exif_image_fname.name

def image_shrink(filename2shrink):
    ''' deprecated'''
    im = pg_Image(filename2shrink)
    im.quality(80)
    im.scale('85x85')
    im.write(filename2shrink)
    return filename2shrink


def CheckImageSize(filename):
    file_stats = os.stat(filename)
    filesize = file_stats.st_size
    return filesize

def CheckImageAspectRatio(filename):
    img = cv.imread(filename)
    if img is not None:
        # rows, columns, c_channels = im.shape
        # print (img.shape)
        # Note: video media won't respond to the
        # dimension request/cv2 open
        return img.shape
    elif img is None:
        # bsky must have height and width dimensions of at least 1
        # We are returning these values as a fallback
        # Which is currently (may 2024) triggered if media is video
        # this will get deprecated by video conversion
        # return (1,1,3)
        return None
