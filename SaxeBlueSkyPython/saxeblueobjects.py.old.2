''' docstring '''
# -*- mode: python; python-indent-offset: 4 -*-
import copy
import requests
import json
import time
import math
import base_repr
import base64
import random

# import ticktocktime
# import SaxeBlueSkyPython
# from SaxeBlueSkyPython import ticktocktime 
from SaxeBlueSkyPython.ticktocktime import  unix_time_now, bsky_time_now
# from ZulkiBlueFlake import bsky_tid
from ZulkiBlueFlake.bsky_tid import bsky_tid_obj



class SimplePostQueue:
    ''' queue for simple bsky post
    passing in an instance of BskyCredentials
    '''
    def __init__(self,bsky_crd):
        self.s_p_queue = []
        self.rcode_list = []
        self.bsky_cred = bsky_crd
        self.API_URL = \
            'https://bsky.social/xrpc/com.atproto.repo.createRecord'
        self.p_template = {
            
            'repo': 'DID_credentials',
            'collection': 'app.bsky.feed.post',
            'rkey': 'string', # need a unique key here for each post
            # 'validate': bool (False),
            #'labels': [],
            'record': {
                'text' : 'text2post',
                'createdAt': 'now-time',
                '$type': 'app.bsky.feed.post',
                'langs': ['en'],
            }
        }
        self.h_template = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'Bearer <TOKEN>',
        }

    def item_craft (self, rawentry):
        ''' compose a simple bsky post '''
        URL = self.API_URL
        DID = self.bsky_cred.myDID()
        HANDLE = self.bsky_cred.myHandle()
        ses_tok = self.bsky_cred.mySessionToken()
        
        # form_text = rawentry['basic_text'] # Change to clean_text
        form_text = rawentry['cleaned_basic_text'] # Change to clean_text
        
        text2post = form_text[0:298] # Blue sky limit is 300 char
        create_time = bsky_time_now()
        # Create unique record id/rkey
        # rec_id = timestamp_id_create (text2post) # ignore arg
        my_TID = bsky_tid_obj ()
        rec_id =  my_TID.tid_generate()
        header_entry = self.h_template
        header_entry['Authorization'] = 'Bearer ' + ses_tok

        payload_entry = self.p_template
        payload_entry['repo'] = DID
        payload_entry['rkey'] = rec_id
        payload_entry['record']['text'] = text2post
        # Testing problem with create time being same as previous post
        payload_entry['record']['createdAt'] = create_time
        time.sleep(1)
        

        # Change entry from tuple to dict or something
        entry = {
            'URL': URL ,
            'header_entry':header_entry,
            'payload_entry':payload_entry
            }
        insert = copy.deepcopy(entry)
        self.s_p_queue.append(insert)

        return insert

    def update_tokens(self):
        # print ("selfie:" )
        # print ()
        # print (self.bsky_cred.echo())
        self.bsky_cred.session_refresh()
        # print ("updated selfie:")
        # print (self.bsky_cred.echo())
        return

    def json_queue (self):
        print (json.dumps(self.s_p_queue))
        return

    def post_simple (self):
        return

    def upload_blobs(self):
        return

    def post_media(self):
        return
    
    def post_all_in_queue(self):
        for i in self.s_p_queue:
            # update the session and refresh tokens right before calling
            # the post
            
            # self.update_tokens()

            
            p_1 =i.get('URL')
            p_2 =i.get('header_entry')
            p_3 =i.get('payload_entry')
            
           
            rcode = post_the_post(p_1, p_2, p_3)
            self.rcode_list.append(rcode)
        # End For Loop
        return self.rcode_list


# End Class


# Start Functions

def post_the_post(URL,header_entry,payload_entry):
    payload = json.dumps (payload_entry)
    r = requests.request("POST",URL,headers=header_entry,data=payload)
    #     r = requests.post(URL,headers=header_entry,data=payload)
    print ()
    print ('*****************')
    print ("Payload is: ")
    print (payload)
    print ()
    print ("Header is: ")
    print (header_entry)
    
    if r.status_code != 200:
        print ("Status Code", r.status_code)
        print ("Message", r.text)
        raise Exception("Status code other than 200 indicates a problem")
    
    # implied else     elif r.status_code == 200:

    
    print ("Status Code", r.status_code)
    print ("Message", r.text)
    print (json.dumps(r.json()))
    time.sleep(1) # sleep 5 seconds before posting again
    
    return r


def PostXwalk():
    ''' dummy '''
    return


