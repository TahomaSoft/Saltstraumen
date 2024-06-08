'''
Functions

'''
import sys
import copy
import os
import tempfile
import shutil
import json
import cv2 as cv
from PIL import Image # PIL is Pillow
# from pgmagick import gminfo
# from pgmagick import Image as pg_Image
from  blue_payload import BluPostPayload
# removed .


MAX_SIZE = (1.00 * 10 **6) - 100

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


    
def eval_webp2shrink(pload,image_i):
    i =image_i
    lcl_img_pload = pload['record']['embed']
    image_fnme = lcl_img_pload['images'][i]['image']['ref']['$link']

    # Test size; needs to be less than 995k
    size_f=CheckImageSize(image_fnme)
    if size_f <=MAX_SIZE:
        return image_fnme

    if size_f > MAX_SIZE:
        while size_f > MAX_SIZE:
            
            image_fnme = shrink_webp(image_fnme)
            size_f=CheckImageSize(image_fnme)


        
        return image_fnme

    
    

def shrink_webp(in_fname):
    ''' need to shrink below MAX_SIZE
        recursive function
    '''
    file_stats = os.stat(in_fname)
    filesize = file_stats.st_size
    output_format = 'webp'
    shrink_ratio = filesize/MAX_SIZE

    if filesize < MAX_SIZE: # recursion bailout
        return in_fname

    if shrink_ratio <= 1: # recursion bailout
        return in_fname

    elif shrink_ratio < 1.1:
        # just degrade quality a bit

        with Image.open(in_fname) as oim:

            with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as out_f:
                oim.save(out_f,quality=40, optimize=True, format=output_format)
                print ('filesize,shrink_ratio, opti file: ', filesize, shrink_ratio, out_f.name)
                # shrink_webp(out_f.name)
        return out_f.name

    elif shrink_ratio >=1.1:
        # first reduce resolution, then quality
        i_shrink = 1/shrink_ratio # invert shrink ratio
        with Image.open(in_fname) as oim:
            output_format = 'webp'
            s_img_w = float (oim.size[0])
            s_img_h = float (oim.size[1])

            n_img_w = int(s_img_w * i_shrink)
            n_img_h = int(s_img_h * i_shrink)

            new_img = oim.resize((n_img_w, n_img_h), Image.Resampling.LANCZOS)

            with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as out_f:
                new_img.save(out_f,quality=100, optimize=True, format=output_format)
                # shrink_webp(out_f.name)
        return out_f.name




# ****************

def vid_detect(rawentry,counter):
    i = counter
    got_vid = bool (False)

        
    if 'video' in rawentry['SetMediaElements'][i]['media_type']:
        got_vid = bool (True)

    return got_vid



def vid_fix(rawentry, counter):
    ''' remove loop '''
    i = counter
                
    if 'video' in rawentry['SetMediaElements'][i]['media_type']:
        v_f_name = rawentry['SetMediaElements'][i]['localFilePath']
        new_i_name = vid_to_still(v_f_name)
        # print (new_i_name)
        return new_i_name
    else:
        # won't be converting file at this time, so file name stays the same
        i_f_name = rawentry['SetMediaElements'][i]['localFilePath']
        return i_f_name


def remove_EXIF(pload, image_i):
    i =image_i
    lcl_img_pload = pload['record']['embed']
    image_fnme = lcl_img_pload['images'][i]['image']['ref']['$link']
    tmp_fname = imageEXIFdataRemove(image_fnme)
    return tmp_fname
          
        
def media_2webp(pload, image_i):
    i = image_i
    lcl_img_pload = pload['record']['embed']
    image_fnme = lcl_img_pload['images'][i]['image']['ref']['$link']
    tmp_fname = img_to_webp(image_fnme)
         
    return tmp_fname

   
def vid_to_still(filename_in):
    '''Convert video to a still
    write to a new temp file
    return temp file name
    '''
    time_code_still="00:00:01"
    ts = ' -ss ' + time_code_still + ' ' # -ss option
    with tempfile.NamedTemporaryFile(mode='w+b',delete=False) as file_out:
        # create ffmpeg command string
        file_type = ' -f webp '  # -f option
        num_frames = 1      # -vframes Option
        v_frames = ' -vframes ' + str(num_frames) + ' '
        filename_out = file_out.name
        ff = 'ffmpeg -y ' # ffmpeg command with overwrite output option yes
        ff_command = ff + ' -i ' + filename_in + file_type + v_frames +  ts + filename_out
        # print (ff_command)
        os.system (ff_command)

    return filename_out

def DEPPPget_img_fnames(rawentry,num_media):
    f_list = []
    num_media = len (rawentry.get('SetMediaElements'))

    for i in range (num_media):
        i_name = self.orig_entry['SetMediaElements'][i]['localFilePath']
        f_list.append(i_name)

        return f_list


def check_img_size(filename):

    file_stats = os.stat(filename)
    filesize = file_stats.st_size
    # print ('FileName, Filesize: ', filename, filesize)
    return filesize

def img_to_webp(orig_imagefilename):
    with Image.open(orig_imagefilename) as oim:
        # img_fmt = oim.format # don't care what type

        output_format = 'webp'

        with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as output_image_f:
            oim.save(output_image_f, format=output_format)

        return output_image_f.name

def media_metadat (pload,image_i):
    ''' Check media for various things and update info.
    like aspect ratio, filesize, mimeType, etc
    '''
    i = image_i
    # print (json.dumps(pload))
    file_type =  'image/webp'

    lcl_img_pload = pload['record']['embed'] 
        
    image_fnme = lcl_img_pload['images'][i]['image']['ref']['$link']


    neu_image_dict = {
        'height': 0,
        'width': 0,
        'mimeType': 'TBD',
        'size': 0
    }
        
     
    image_fnme = lcl_img_pload['images'][i]['image']['ref']['$link']

    file_stats = os.stat(image_fnme)
    filesize = file_stats.st_size

    with Image.open(image_fnme) as oim:
        img_w = oim.size[0]
        img_h = oim.size[1]

    neu_image_dict['height'] = img_h
    neu_image_dict['width'] = img_w
    neu_image_dict['mimeType'] = file_type
    neu_image_dict['size'] = filesize
        
    return neu_image_dict

def media_alt_txt (rawentry, image_i):
    ''' Add the alt text to the image
    '''

    i = image_i
    s_alt_txt = str (rawentry['alt_text_vector'][i])
    # remove extra crud
    if len(s_alt_txt) > 2:
        a_alt_txt = s_alt_txt[2:-2]
        # print ('ALTTXT: ', a_alt_txt)
        neu_alt_txt=str(a_alt_txt)

    elif len(s_alt_txt) <=2:
        neu_alt_txt=str(s_alt_txt)
        # print (neu_image_dict)

    return neu_alt_txt

    
 
def update_img_type(media_element_2update):
    ''' used to change media entry types to webp after conversion'''
    m_e_u = media_element_2update
    m_e_u ['media_type'] = 'image/webp'
    m_e_u ['medium_type'] = 'image'

    return m_e_u    # media_element_updated

def DEPOupdate_img_size(media_element_2update):
    m_e_u = media_element_2update
    # Recompute file size

    return m_e_u

def imageEXIFdataRemove(orig_imagefilename):
    with Image.open(orig_imagefilename) as oim:
        img_fmt = oim.format
        # next 3 lines strip exif
        data = list(oim.getdata())
        image_without_exif = Image.new(oim.mode, oim.size)
        image_without_exif.putdata(data)

        with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as no_exif_image_fname:
            image_without_exif.save(no_exif_image_fname, format=img_fmt)

        return no_exif_image_fname.name
