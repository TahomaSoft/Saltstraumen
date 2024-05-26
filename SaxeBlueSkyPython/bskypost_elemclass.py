'''
Item and Queue classes and functions
fitting the atproto rubric, lexicon, etc
'''
# import copy

import json
import time
import requests
# import math
# import base_repr
# import base64
# import random

from . import ZulkiBlueFlake
from . ZulkiBlueFlake import bsky_tid
from . ZulkiBlueFlake.bsky_tid import bsky_tid_obj
from . import ticktocktime
from . ticktocktime import  unix_time_now, bsky_time_now
from . import blue_dicts
from . blue_dicts import BluHeaders, BluUrlDict
from . blue_dicts import BluPayload, BluImgEmb
from . bsky_mediamash_class import BskyMediaItem


class BskyPostItem:
    '''
    Class to hold detail for a bluesky post.
    Simple to those with media.
    Skip facets for now, add later
    '''


    def __init__(self,bsky_cred,rawentry):
        '''
        bsky_cred is credentials needed for bluesky.
        rawentry is data from fediverse post to use
        Big list of instance objects
        '''
        self.bsky_cred=bsky_cred
        self.rawentry=rawentry
        self.has_media=bool(False) # Default
        self.has_facets=bool(False) # Default
        self.has_content_warn=bool(False) # Default
        self.is_sensitive=bool(False) # Default
        self.rec_id=0 # Starting Value
        self.create_time="" # Starting Value
        self.text2post="" # Starting Value
        self.DID="" # Starting Value
        self.HANDLE="" # Starting Value
        self.ses_tok="" # Starting Value
        self.API_URL="" # Starting Value
        self.language= ['en'] # Relax this later
        self.payload_entry={}
        self.blob_links=[]
        self.header_entry = {}
        
    def standard_workflow(self):

        self.update_tokens()
        self.add_basic_creds()
        self.createRecord_header()
        self.create_payload_skel()
        self.create_TID()
        self.createAT_time()
        self.add_basic_payload()
        # Missing via url add somehow

        media_bool = self.check4media()
        # print ('media_bool:', media_bool)
        # media_bool = bool(False) # For testing
        if media_bool == bool (True): # if true add media, check for sensitive
            # run approp methods in bsky_mediaMash_class
            # print (json.dumps(self.rawentry))
            media_material_dict = BskyMediaItem(self.rawentry)
            # print ('prep blob!')
            #  do a bunch of steps here that were in FediXbsky
            
            # check media type, convert if vid to one frame webp
            media_material_dict.vid_detect()
            
            #   self.blob_prep_upload()

            self.update_tokens() # update tokens and header after blob upload
            self.createRecord_header()
            media_material_dict.add_media_items()

            # if check4sensitive is true, apply one of the sensitive labels
            # (porn,nudity,suggestive)
            sensi_bool=self.check4sensitive()
            # print (sensi_bool)

            # Move labels to media element class
            # media_material_dict.add_cwarn_labels('')
            if sensi_bool:
                media_material_dict.add_cwarn_labels('porn')

            else:

                doNothing = bool(True)

        else:

            doNothing = bool(True)

        self.check4facets()
        # self.post_the_post()
        self.time_pauser()

        # print (json.dumps(self.payload_entry))

        return

    

    def check4media(self):
        if self.rawentry.get('has_media') == bool (True):
            # print ('true')
            # print (json.dumps(self.rawentry))
            return bool (True)
        
        elif self.rawentry.get('has_media') == bool (False):
            # print ('false')
            return bool (False)

        else:
            return bool (False) # Should not reach here.


    # stub for now
    def check4facets(self):
        return

    # stub for now
    def check4links(self): # might be redundant with facets
        return

    def check4sensitive(self):
        '''Check for content sensitivity'''
        self.is_sensitive = self.rawentry['sensitive_post']
        return self.is_sensitive


    def blob_prep_upload(self):
        sr_sme=self.rawentry['SetMediaElements']   # issue point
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

    def blob_upload(self,blob_header, URL, image_path):
        '''
        Upload the blob with preformatted header and other info

        '''
        with open (image_path, "rb") as imagefile:
            blob_bytes = imagefile.read()

            # this size limit is specified in the app.bsky.embed.images lexicon
            if len(blob_bytes) > 976550:
                raise Exception (
                    "image file size too large. 976.56KB maximum, got: ", {len(blob_bytes)}
                )

        r = requests.post(URL, headers=blob_header, data=blob_bytes)
        if r.status_code != 200:
            print ("Blob upload class method")
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            print ("Header: ")
            print (json.dumps(blob_header))
            print ("Payload: ")
            # print (blob_payload)

            raise Exception("Status code other than 200 indicates a problem")

        elif r.status_code == 200:
            j = json.loads(r.text)
            b = j.get('blob')
            ref = b.get('ref')
            bsky_link = ref.get('$link')

            print ('blob up!')

        return bsky_link


    def update_tokens(self):
        '''update access tokens'''
        self.bsky_cred.session_refresh()
        return

    def rawentry_contents_json (self):
        print (json.dumps(self.rawentry)) # Add what to dump
        return

    def time_pauser(self,timefloat=0.10):
        '''
        Pause for small period of time (timefloat)
        to space out timing of posts, record ids,
        and/or createdAt times.

        In particular, createdAt times need to be a few
        10**(-2) seconds apart or so.
        '''

        time.sleep(timefloat)
        return

    def create_TID(self):
        my_TID = bsky_tid_obj ()
        self.rec_id = my_TID.tid_generate()
        return self.rec_id

    def createAT_time(self):
        self.create_time = bsky_time_now()
        return self.create_time

    def add_basic_creds(self):
        self.DID = self.bsky_cred.myDID()
        self.HANDLE = self.bsky_cred.myHandle()
        self.ses_tok = self.bsky_cred.mySessionToken()
        return

    def print_basic_creds_json(self):
        print (self.bsky_cred.json())
        return

    def create_payload_skel(self):
        self.payload_entry=BluPayload.post_minpayload_t
        # print (json.dumps (self.payload_entry))
        return

    def add_basic_payload(self):
        self.payload_entry['repo'] = self.DID
        self.payload_entry['rkey'] = self.rec_id
        form_text = self.rawentry['cleaned_basic_text']
        self.text2post = form_text[0:298] # Blue sky limit is 300 char
        self.payload_entry['record']['text'] = self.text2post
        self.payload_entry['record']['createdAt'] = self.create_time
        return

    def DEPRECATEDadd_media_items(self):
        '''
        Amend Basic Items with media items
        '''
        sr_sme=self.rawentry['SetMediaElements']
        # Main addendum to basic payload data
        sr_atv=self.rawentry.get('alt_text_vector')

        m_pld_andum = BluImgEmb.image_embed_intern_dict
        imgs = len (self.blob_links)
        img_hd = []
        for i in range (imgs):
            im_dets = BluImgEmb.image_detail_dict
            im_dets['images'][i]['alt'] = str(sr_atv[i])

            im_dets['images'][i]['aspectRatio']['height']=sr_sme[i]['aspectRatio']['height']
            im_dets['images'][i]['aspectRatio']['width']=sr_sme[i]['aspectRatio']['width']
            im_dets['images'][i]['image']['$type'] = 'blob'
            im_dets['images'][i]['image']['ref']['$link'] = self.blob_links[i]
            im_dets['images'][i]['image']['mimeType'] = sr_sme[i]['media_type']
            im_dets['images'][i]['image']['size'] = sr_sme[i]['media_size_calculated']
            m_pld_andum['embed']['images']=im_dets['images']
            self.payload_entry['record'].update(m_pld_andum)
            # print (json.dumps(self.payload_entry))

        return

    def add_facets(self):
        return

    def createRecord_header(self):
        self.header_entry = BluHeaders.post_h_template
        self.header_entry['Authorization'] = 'Bearer ' + self.ses_tok
        return

    def uploadBlob_header(self, blobMimeType):
        # Will need to be followed by create record header op
        blob_header_entry = BluHeaders.blob_h_template
        # update header with blob mime type
        blob_header_entry['Content-Type'] = blobMimeType
        # blob_header_entry['Content-Type'] = '*/*'

        blob_header_entry['Authorization'] = 'Bearer ' + self.ses_tok
        return blob_header_entry

    # def create_payload(self): # duplicative?
    #    return

    def post_the_post(self):

        payload = json.dumps (self.payload_entry)
        URL=BluUrlDict.bskyURLdict.get ('Create_Record')

        r = requests.request("POST",URL,headers=self.header_entry,data=payload)
        print (r)

        if r.status_code != 200:
            print ("post_the_post class method")
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            print ("Header: ")
            print (json.dumps(self.header_entry))
            print ("Payload: ")
            print (payload)
            raise Exception("Status code other than 200 indicates a problem")

        # implied else     elif r.status_code == 200:
        return r



    # Deprecated

    def DEPRECATEDadd_cw_labels(self,def_label='sexual'):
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
