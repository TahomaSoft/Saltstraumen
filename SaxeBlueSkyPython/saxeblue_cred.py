'''
Class for managing blue sky credentials
simplifying from earlier versions
session and refresh tokens are volatile.
So not storing them.
but am storing static instance items
like DID, handle, app_passwd


'''


import json
import requests
from . blue_dicts import BluUrlDict #, blu_credentials_dict
# from SaxeBlueSkyPython.blue_dicts import BluCredDict, BluUrlDict

class BskyCredentials:
    def __init__(self,handle,app_passwd):
        #self.cred = blu_credentials_dict
        self.handle=handle
        self.app_passwd=app_passwd
        self.did=''
        
        
    def get_did(self):

        handle_header = {
            'Accept': 'application/json'
        }
        i_url = BluUrlDict()
        URL = i_url.did_url()
        

        payload =  {'handle': self.handle}

        r = requests.get(URL, headers=handle_header, params=payload)

        if r.status_code != 200:
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            raise Exception("Status code other than 200 indicates a problem")

        elif r.status_code == 200:
            roughdid = r.text
            jsondid = json.loads(roughdid)
            did = jsondid.get('did')
            self.did = did
        else:
            print ("we are lost")

        return self.did

    def myDID (self):
        return self.did

    def myHandle(self):
        return self.handle

    def start_session(self):
        i_URL = BluUrlDict()
        URL = i_URL.create_sess_url()

        content_info_header = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        prepayload = {
            'identifier':self.did,
            'password': self.app_passwd
        }

        payload = json.dumps(prepayload)

        r = requests.post(URL, headers=content_info_header, data=payload)

        if r.status_code != 200:
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            raise Exception("Status code other than 200 indicates a problem")

        elif r.status_code == 200:
            temp_i = json.loads (r.text)
            print ("temp_i: ")
            print (json.dumps(temp_i))
            print ()
            session_token = temp_i.get('accessJwt')
            refresh_token = temp_i.get('refreshJwt')

            tokens = {
                'session_token': session_token,
                'refresh_token': refresh_token
            }

        print ('tokens')    
        print (json.dumps(tokens))
        return tokens

    
    def session_refresh(self, tokens):
        url_list = BluUrlDict()
        URL = url_list.refresh_sess_url()
                
        refresh_token_header = {
            'Accept': 'application/json',
            'Authorization': 'Bearer ' + tokens['refresh_token']
        }
        payload = {}

        r = requests.post(URL, headers=refresh_token_header, data=payload)

        if r.status_code != 200:
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            raise Exception("Status code other than 200 indicates a problem")

        elif r.status_code == 200:
            temp_i = json.loads (r.text)
            # print ("temp_i: ", temp_i)
            session_token = temp_i.get('accessJwt')
            refresh_token = temp_i.get('refreshJwt')
            tokens = {
                'session_token': session_token,
                'refresh_token': refresh_token
            }

    
        return tokens



