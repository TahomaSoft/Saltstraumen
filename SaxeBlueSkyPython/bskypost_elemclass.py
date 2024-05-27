'''
Item and Queue classes and functions
fitting the atproto rubric, lexicon, etc
'''
import copy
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
from . bsky_mediamash_class import BskyMediaMush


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
        self.image_detail = {}
        self.num_media = 0
        
    def standard_workflow(self):

        payload_update = {}
        self.update_tokens()
        self.add_basic_creds()
        self.createRecord_header()
        self.create_payload_skel()
        self.create_TID()
        self.createAT_time()
        self.add_basic_payload()

        

        
        media_bool = self.check4media()
        print ('media_bool:', media_bool)
        
        if media_bool == bool (True): # if true add media, check for sensitive
            self.image_detail = copy.deepcopy(BluImgEmb.image_detail_dict)
            media_material_flux = BskyMediaMush(self.rawentry)
         
            if media_material_flux.vid_detect() == bool (True):
                # Convert videos to webp, return new name
                new_fnames=media_material_flux.vid_fix()

                self.add_image_f_names(new_fnames)
                
            elif media_material_flux.vid_detect() == bool (False):
                # get filenames for non video cases of media-containing posts
                i_fnames = media_material_flux.get_img_fnames()
                self.add_image_f_names(i_fnames)

            num_media = len (self.rawentry.get('SetMediaElements'))
            self.num_media = num_media # add this to help blob upload
                
            for i in range (num_media):
                m_fixup=media_material_flux.media_fixup (self.image_detail, i)
                self.payload_entry.update(m_fixup)
                
                meta_fixup = media_material_flux.media_metadat (self.image_detail, i)
                self.payload_entry.update(meta_fixup)
                
                alt_t_fixup = media_material_flux.media_alt_txt (self.image_detail, i)
                self.payload_entry.update(alt_t_fixup)
                
    
        if media_bool == bool (False):
            self.check4facets()
            self.update_tokens()
            self.createRecord_header()
            self.post_the_post()
            self.time_pauser()

        if media_bool == bool (True):
            self.check4facets()
            self.update_tokens() # update tokens and header after blob upload
            self.createRecord_header()

            # if check4sensitive is true, apply one of the sensitive labels
            # (porn,nudity,suggestive)
            sensi_bool=self.check4sensitive()
            # print (sensi_bool)
            
            if sensi_bool:
                b_label = media_material_flux.add_cwarn_labels('porn') # change this
                self.payload_entry['record'] |= b_label
                
                
            else:
                # don't change the sensitive stuff
                doNothing = bool(True)
                
            # self.blob_prep_upload()     
            self.post_the_post()
            self.time_pauser()
                
        return

    def add_image_f_names(self,new_fnames):
        i = len (new_fnames)
        for j in range (i):
            self.image_detail['images'][j]['image']['ref']['$link']=new_fnames[j]
        return
    

    def check4media(self):
        if self.rawentry.get('has_media') == bool (True):
        
            return bool (True)
        
        elif self.rawentry.get('has_media') == bool (False):
            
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
        entry=self.payload_entry['images']
        blobs=self.num_media
                                
        URL=BluUrlDict.bskyURLdict.get ('Blob_Up')
        
        for i in range(blobs):
            # Loop over blobs
            image_mime_type = entry[i]['image']['mimeType']
            # note that right now, entry contains local file path.
            # Will be updated by blob upload with bsky atproto link
            image_file_path = entry[i]['image']['ref']['$link'] 


            blob_header = self.uploadBlob_header(image_mime_type)
            bluebloblink = self.blob_upload(blob_header,URL,image_file_path)
            # self.blob_links.append(bluebloblink) 
            self.payload_entry['images'][i]['image']['ref']['$link'] = bluebloblink
            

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

    def media_payload_primer(self):
        # print (json.dumps(self.payload_entry))
        m_pld_addum = copy.deepcopy(BluImgEmb.image_embed_intern_dict)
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

    
    def post_the_post(self):
        payload = json.dumps (self.payload_entry)
        print ('****** PAYLOAD ******')
        print (payload)
        URL=BluUrlDict.bskyURLdict.get ('Create_Record')

        # r = requests.request("POST",URL,headers=self.header_entry,data=payload)
        r =200
        

        '''
        if r.status_code != 200:
            print ("post_the_post class method")
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            print ("Header: ")
            print (json.dumps(self.header_entry))
            print ("Payload: ")
            print (payload)
            raise Exception("Status code other than 200 indicates a problem")
        '''
        self.payload_entry = {}
        payload = {}
        return r



    
