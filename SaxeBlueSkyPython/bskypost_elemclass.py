'''
Item and Queue classes and functions
fitting the atproto rubric, lexicon, etc
'''
import copy
import json
import time
import requests
import itertools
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
from . blue_dicts import BluHeaders, BluUrlDict, BluPayload
from . bsky_media_funcs import * # eval_webp2shrink
from . import blue_post_funcs
from . blue_post_funcs import blob_prep_upload

class BskyPostItem:
    '''
    Class to hold detail for a bluesky post.
    Simple to those with media.
    Skip facets for now, add later
    '''

    id_iter = itertools.count()

    def __init__(self,bsky_cred,rawentry):
        '''
        bsky_cred is credentials needed for bluesky.
        rawentry is data from fediverse post to use
        Big list of instance objects
        '''
        self.i_id = next(self.id_iter)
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
        p_load = BluPayload()
        
        payload_update = {}
        self.update_tokens()
        self.add_basic_creds()
        self.createRecord_header()
        p_load.min_p_dict_load()

        self.create_TID()
        self.createAT_time()
        
        self.add_basic_payload(p_load)

        media_bool = self.check4media()
        
        if media_bool == bool(True):
            
            self.num_media = len (self.rawentry.get('SetMediaElements'))
            # self.num_media = 4 # Testing
            for i in range (self.num_media):
                p_load.image_detail_dict_load(i)
                        
            p_load.init_add_media_fls(self.rawentry, self.num_media)
            p_load.add_img2embed()
            p_load.add_emb2draft_payload()

            # print (json.dumps({'leading_spacer': '*************'}))
            # print (json.dumps({'a print_all': '*'}))
            # p_load.print_all()
            #print (json.dumps({'trailing spacer': '*************'}))
            # print (json.dumps({'leading spacer': '*************'}))
            # print (json.dumps({'pre_fix':'next'}))
            
            # p_load.print_all()
            # print (json.dumps({'trailing spacer': '*************'}))
            
            self.fix_media(p_load)
            #print (json.dumps({'leading spacer': '*************'}))
            #print (json.dumps({}))
            #print (json.dumps({'post_fix':'next'}))
            #print (json.dumps({}))
            #p_load.print_all()
            # print (json.dumps({'trailing spacer': '*************'}))
            
            self.if_sensitive(p_load)
            
            b_links = blob_prep_upload(self.num_media,p_load.draft_payload,self.ses_tok)
            for t in range (self.num_media):
                # update pload with file name links 
                p_load.fname_update(b_links[t],t)
            self.write2payload(p_load)
            
            
        elif media_bool == bool(True):
            self.write2payload(p_load)
            
        print (json.dumps({'self.print_payload_entry': '***'}))
        print (json.dumps(self.payload_entry))
        self.check4facets()
        self.update_tokens() # update tokens and header after blob upload
        self.createRecord_header()
        self.post_the_post()
        self.time_pauser()
 
        return

    def fix_media(self, p_load):
        ''' revising this to loop through everything first,
        then run if statement
        '''
                
        # print (json.dumps({'tmp_load': tmp_load}))
        
        for i in range (self.num_media):
            
            if vid_detect(self.rawentry,i) == bool (True):
                # Convert videos to webp, return new name
                img_name=vid_fix(self.rawentry,i)
                p_load.fname_update(img_name,i)
                
                
                meta_fixup = media_metadat (p_load.draft_payload,i)
                p_load.metad_update(meta_fixup,i)

            
            if vid_detect(self.rawentry,i) == bool (False):
                # Want if here instead of elif to revaluate
                # and pick up conversion of video to still image
           
                no_EXIF = remove_EXIF(p_load.draft_payload,i)
                p_load.fname_update(no_EXIF, i)

                
                m_2webp=media_2webp (p_load.draft_payload,i)
                p_load.fname_update(m_2webp,i)
                

                shrinky = eval_webp2shrink(p_load.draft_payload,i)
                p_load.fname_update(shrinky, i)

                                
                meta_fixup = media_metadat (p_load.draft_payload,i)
                p_load.metad_update(meta_fixup,i)
                
                alt_t_fixup = media_alt_txt (self.rawentry,i)
                p_load.altt_update(alt_t_fixup,i)


            # end if

        # end for
                
        return

    def if_sensitive(self,p_load):
        
        # if check4sensitive is true, apply one of the sensitive labels
        # (porn,nudity,suggestive)
        sensi_bool=self.check4sensitive()
        # print (sensi_bool)
        
        if sensi_bool:
            b_label = 'porn'
            p_load.add_cwarn_labels (b_label)
                              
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

    def write2payload(self,p_load):
        self.payload_entry=p_load.payload_exgest()
        return

   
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

    #def create_payload_skel(self,p_loader):
    #    p_loader.add_skel()
        #p_loader.pr_drf_pload()
        
        
     #   return # payload_update

    def add_basic_payload(self,p_loader):
        
        p_loader.add_repo(self.DID)
        p_loader.add_rkey(self.rec_id)
        
        form_text = self.rawentry['cleaned_basic_text']
        self.text2post = form_text[0:298] # Blue sky limit is 300 char

        p_loader.add_text(self.text2post)
        p_loader.add_create_time(self.create_time)
        
        return


    # def media_payload_primer(self):
        # print (json.dumps(self.payload_entry))
        # m_pld_addum = copy.deepcopy(BluImgEmb.image_embed_intern_dict)
        # return
        
    
    def add_facets(self):
        return

    def createRecord_header(self):
        bh=BluHeaders()
        self.header_entry = bh.post_h_template
        self.header_entry['Authorization'] = 'Bearer ' + self.ses_tok
        return

    
    
    def post_the_post(self):
        payload = json.dumps (self.payload_entry)
        print ('****** PAYLOAD ******')
        print (payload)
        i_url = BluUrlDict()
        URL=i_url.create_sess_url()

        r = requests.post(URL,headers=self.header_entry,data=payload)
        
                
        if r.status_code != 200:
            print ("post_the_post class method")
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            print ("Header: ")
            print (json.dumps(self.header_entry))
            print ("Payload: ")
            print (payload)
            # raise Exception("Status code other than 200 indicates a problem")

        else:
            print ("Posting Success")
            print (r.status_code)
        
        self.payload_entry = {}
        payload = {}
        return r



    
