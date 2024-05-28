import sys
import os
import copy
import tempfile
import json

from PIL import Image # PIL is Pillow

from . bsky_media_funcs import CheckImageAspectRatio, CheckImageSize
# from ffmpeg import FFmpeg, FFmpegFileNotFound, FFmpegInvalidCommand
from . blue_dicts import BluImgEmb


# setting path


'''
Class for holding and working with bluesky media objects.
Will be inherited by the main class for bluesky objects/posts/entries.
This class to hold one media element per post (up to four per post).

Intention too is to simplfy the complexity of the main class for
bluesky post entries.
'''

MAX_SIZE = (1.00 * 10 **6) - 100

class BskyMediaMush: # (..)?
    '''
    Takes the raw entry,
    eventually returns the dict portion
    needed to describe the media structure
    for later insertion into the payload
    dict.
    '''
    # Class variables

    ''' put templates here'''

    def __init__ (self,rawentry):

        # self.orig_entry = copy.deepcopy (rawentry['set_media_elements'])
        self.orig_entry = copy.deepcopy (rawentry)
        # self.orig_entry = rawentry
        self.tmp_entry = {}
        self.modi_entry = {}
        self.blob_links=[]
        # self.payload_entry ={} # check this one
        
    def std_steps(self):
        # Check4media elswhere forks flow to here
        # Check for content warnings
        # Check for Video
        # Convert Video
        # Check images
        # Reduce image size
        # Prep Media uploads: do all steps possible except upload blobs
        # Get the links back from blobs in main bsky element class


        return

    def print_self_orig_entry(self):
        print (json.dumps(self.orig_entry))
        return

    def vid_detect(self):
        # self.print_self_orig_entry()

        # Need to check all media entries for video vs image
        # Check media_type for 'video'
        # Correct medium_type; figure out later why this is inconsistent
        num_media = len (self.orig_entry.get('SetMediaElements'))
        # print (num_media)
        got_vid = bool (False)
        
        for i in range (num_media):
            if 'video' in self.orig_entry['SetMediaElements'][i]['media_type']:
                got_vid = bool (True)
                       
        return got_vid

    def vid_fix(self):
        nf_list = []
        num_media = len (self.orig_entry.get('SetMediaElements'))        
        for i in range (num_media):
            if 'video' in self.orig_entry['SetMediaElements'][i]['media_type']:
                v_f_name = self.orig_entry['SetMediaElements'][i]['localFilePath']
                new_i_name = self.vid_to_still(v_f_name)
                # print (new_i_name)
                nf_list.append(new_i_name)
            else:
                # won't be converting file at this time, so file name stays the same
                i_f_name = self.orig_entry['SetMediaElements'][i]['localFilePath'] 
                nf_list.append(i_f_name)
                
        return nf_list

    def media_fixup (self,image_dict, image_i):
        ''' Test image files, convert to webp, check size, reduce
        if needed. Remove exif
        done after conversion of video files to webp
        '''
        
        
        i = image_i
        
        # self.check_image_type(image_dict)
        # print (image_dict)

        neu_image_dict = image_dict
        image_fnme = image_dict['images'][i]['image']['ref']['$link']

        tmp_fname = imageMetadataRemove(image_fnme)
        # read image file, write as webp using PIL/Pillow
        tmp2_fname = self.img_to_webp(tmp_fname)

        # Test size; needs to be less than 995k
        size_f=self.check_img_size(tmp2_fname)
        if size_f > MAX_SIZE:
            tmp3_fname = self.shrink_webp(tmp2_fname)
            neu_image_dict['images'][i]['image']['ref']['$link'] = tmp3_fname

        elif size_f <= MAX_SIZE:
            neu_image_dict['images'][i]['image']['ref']['$link'] = tmp2_fname

        # print (neu_image_dict)
        return neu_image_dict

    def vid_to_still(self,filename_in):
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
    
    def get_img_fnames(self):
        f_list = []
        num_media = len (self.orig_entry.get('SetMediaElements'))        

        for i in range (num_media):
             i_name = self.orig_entry['SetMediaElements'][i]['localFilePath']
             f_list.append(i_name)
        
        return f_list
    
        
    def check_img_size(self, filename):
       
        file_stats = os.stat(filename)
        filesize = file_stats.st_size
        # print ('FileName, Filesize: ', filename, filesize)
        return filesize

    def img_to_webp(self, orig_imagefilename):
        with Image.open(orig_imagefilename) as oim:
            # img_fmt = oim.format # don't care what type
            
            output_format = 'webp'
            
            with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as output_image_f:
                oim.save(output_image_f, format=output_format)

                return output_image_f.name

    def media_metadat (self,image_dict, image_i):
        ''' Check media for various things and update info.
        like aspect ratio, filesize, mimeType, etc
        '''
        i = image_i

        file_type =  'image/webp'
        
        
        # self.check_image_type(image_dict)
        # print (image_dict)

        neu_image_dict = image_dict
        image_fnme = image_dict['images'][i]['image']['ref']['$link']
                       
        file_stats = os.stat(image_fnme)
        filesize = file_stats.st_size
        
        with Image.open(image_fnme) as oim:
            img_w = oim.size[0]
            img_h = oim.size[1]
            
        neu_image_dict['images'][i]['aspectRatio']['height'] = img_h
        neu_image_dict['images'][i]['aspectRatio']['width'] = img_w
        neu_image_dict['images'][i]['image']['mimeType'] = file_type
        neu_image_dict['images'][i]['image']['size'] = filesize

        # print (neu_image_dict)
        return neu_image_dict

    def media_alt_txt (self,image_dict, image_i):
        ''' Add the alt text to the image
        '''
        neu_image_dict = image_dict
        i = image_i
        s_alt_txt = str (self.orig_entry['alt_text_vector'][i])
        # remove extra crud
        if len(s_alt_txt) > 2:
            a_alt_txt = s_alt_txt[2:-2]
            # print ('ALTTXT: ', a_alt_txt)
            neu_image_dict['images'][i]['alt']=str(a_alt_txt)
            
        elif len(s_alt_txt) <=2:
            neu_image_dict['images'][i]['alt']=str(s_alt_txt)
            # print (neu_image_dict)

        return neu_image_dict

    def shrink_webp(self, in_fname):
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
            
        elif shrink_ratio < 1.5:
            # just degrade quality a bit
        
            with Image.open(in_fname) as oim:

                with tempfile.NamedTemporaryFile(mode='w+b', delete=False) as out_f:
                    oim.save(out_f,quality=40, optimize=True, format=output_format)
                    print ('filesize,shrink_ratio, opti file: ', filesize, shrink_ratio, out_f.name)
                    self.shrink_webp(out_f.name)
                    return out_f.name
                
        elif shrink_ratio >=1.5:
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
                    self.shrink_webp(out_f.name)
                    return out_f.name
        
        return out_f.name

    def add_cwarn_labels(self, def_label='porn'): # check this for oops
        '''
        Right now, use yes/no for content warning in bluesky from
        Mastodon. Mastodon has free-text for content warnings, but
        bluesky just has four categories, as of May 2024: from:
        https://docs.bsky.app/docs/advanced-guides/moderation, 13 May
        2024

        * porn which puts a warning on images and can only be clicked
          through if the user is 18+ and has enabled adult content.

        * sexual which behaves like porn but is meant to handle less intense sexual content.

        * graphic-media which behaves like porn but is for violence / gore.

        * nudity which puts a warning on images but isn’t 18+ and defaults to ignore.

        We will default to sexual for now

        Changing to porn as default; sexual seems to be being less restrictive than wanted;
        like sexually suggestive, without nudity

        '''
        # print ('label: ', label)
        
        
        im_label=copy.deepcopy (BluImgEmb.image_label_dict)
        # print ("i am a label: ", json.dumps(im_label))
        # im_label['labels']['$type']['values']['val']=def_label
        add_label = {
            'labels': {
                '$type': 'com.atproto.label.defs#selfLabels',
                'values': [
                    {
                        'val': def_label
                    },
                ],
            },
        }

        im_label |= add_label

        return im_label

      


    def return_fini_media(self):
        return

       
    def DEPRECATEDadd_media_items(self):
        '''
        Amend Basic Items with media items
        '''
        sr_sme=self.orig_entry['SetMediaElements']
        # Main addendum to basic payload data
        sr_atv=self.orig_entry.get('alt_text_vector')

        m_pld_andum = copy.deepcopy(BluImgEmb.image_embed_intern_dict)
        imgs = len (self.blob_links)
        img_hd = []
        for i in range (imgs):
            im_dets = copy.deepcopy(BluImgEmb.image_detail_dict)
            im_dets['images'][i]['alt'] \
                = str(sr_atv[i])

            im_dets['images'][i]['aspectRatio']['height'] \
                =sr_sme[i]['aspectRatio']['height']
            im_dets['images'][i]['aspectRatio']['width'] \
                =sr_sme[i]['aspectRatio']['width']
            im_dets['images'][i]['image']['$type'] \
                = 'blob'
            im_dets['images'][i]['image']['ref']['$link'] \
                = self.blob_links[i]
            im_dets['images'][i]['image']['mimeType'] \
                = sr_sme[i]['media_type']
            im_dets['images'][i]['image']['size'] \
                = sr_sme[i]['media_size_calculated']
            m_pld_andum['embed']['images'] \
                =im_dets['images']

            # self.payload_entry['record'].update(m_pld_andum) # move back to bskyelmclass
            # print (json.dumps(self.payload_entry))

        return

    



    def DEPRECATEDblob_prep_4upload(self):
        sr_sme=self.orig_entry['SetMediaElements']
        blobs=len (sr_sme)
        # print (sr_sme)
        # print (blobs)
        URL=BluUrlDict.bskyURLdict.get ('Blob_Up')
        for i in range(blobs):
            # Loop over blobs
            image_mime_type = sr_sme[i]['media_type']
            image_file_path = sr_sme[i]['localFilePath']
            blob_header = self.uploadBlob_header(image_mime_type)
            bluebloblink = self.blob_upload(blob_header,URL,image_file_path)
            self.blob_links.append(bluebloblink)

        return



# Bad version
'''
    def vid_to_still(self,filename_in):

        time_code_still="00:00:05"
        with tempfile.NamedTemporaryFile(mode='w+b',delete=False) as filename_out:
            print ("File: ",filename_in,filename_out, filename_out.name)
            ffmpeg = (
                FFmpeg()
                .option("y") # overwrite existing output file = yes
                .input(filename_in)
                .output(
                    "/tmp/fofofo.webp",
                    {
                        "vframes": 1, # One frame
                        "ss":time_code_still # grab at time from start
                    },
                )
            )
            try:
                ffmpeg.execute()
            except FFmpegInvalidCommand as exception:
                print("An exception has been occurred!")
                print("- Message from ffmpeg:", exception.message)
                print("- Arguments to execute ffmpeg:", exception.arguments)

        # End with

        return filename_out.name
'''

def update_img_type(media_element_2update):
    ''' used to change media entry types to webp after conversion'''
    m_e_u = media_element_2update
    m_e_u ['media_type'] = 'image/webp'
    m_e_u ['medium_type'] = 'image'
    
    return m_e_u    # media_element_updated

def update_img_size(media_element_2update):
    m_e_u = media_element_2update
    # Recompute file size
    
    return m_e_u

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
