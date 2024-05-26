import sys
import os
import copy
import tempfile
import json

from . bsky_media_funcs import CheckImageAspectRatio, CheckImageSize
from ffmpeg import FFmpeg, FFmpegFileNotFound, FFmpegInvalidCommand
from . blue_dicts import BluImgEmb


# setting path


'''
Class for holding and working with bluesky media objects.
Will be inherited by the main class for bluesky objects/posts/entries.
This class to hold one media element per post (up to four per post).

Intention too is to simplfy the complexity of the main class for
bluesky post entries.
'''


class BskyMediaItem: # (..)?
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
        self.tmp_entry = {}
        self.modi_entry = {}
        self.blob_links=[]
        self.payload_entry ={} # check this one
        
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
        self.print_self_orig_entry()

        # Need to check all media entries for video vs image
        # Check media_type for 'video'
        # Correct medium_type; figure out later why this is inconsistent
        num_media = len (self.orig_entry.get('SetMediaElements'))
        # print (num_media)

        for i in range (num_media):
            if 'video' in self.orig_entry['SetMediaElements'][i]['media_type']:
                self.orig_entry['SetMediaElements'][i]['medium_type'] = 'video'
                v_f_name = self.orig_entry['SetMediaElements'][i]['localFilePath']
                new_i_name = self.vid_to_still(v_f_name)
                # print (new_i_name)
                self.orig_entry['SetMediaElements'][i]['localFilePath'] = new_i_name

                # update media info now to webp and image
                self.print_self_orig_entry()
        return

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

    def check_img_size(self):
        return

    def img_to_webp(self, stuff):
        return

    def shrink_webp(self, stuff):
        return

    def add_cwarn_labels(self, def_label='porn'):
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

        im_label=BluImgEmb.image_label_dict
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
        # print ("NOW i am a label: ", json.dumps(im_label))
        # print("pre union: ", json.dumps(self.payload_entry))
        self.payload_entry['record'] |= im_label
        # print("post union: ", json.dumps(self.payload_entry))
        return

      


    def return_fini_media(self):
        return


    def add_media_items(self):
        '''
        Amend Basic Items with media items
        '''
        sr_sme=self.orig_entry['SetMediaElements']
        # Main addendum to basic payload data
        sr_atv=self.orig_entry.get('alt_text_vector')

        m_pld_andum = BluImgEmb.image_embed_intern_dict
        imgs = len (self.blob_links)
        img_hd = []
        for i in range (imgs):
            im_dets = BluImgEmb.image_detail_dict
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

