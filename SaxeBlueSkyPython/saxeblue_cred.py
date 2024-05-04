''' docstring '''
# -*- mode: python; python-indent-offset: 4 -*-

import json
import requests
from SaxeBlueSkyPython.blue_dicts import BluCredDict, BluUrlDict

class BskyCredentials:
    def __init__(self):
        self.cred = BluCredDict.credentials_dict

    def printCred(self):
        print (self.cred)

    def _getHandle(self):
        return self.cred['handle']

    def set_handle(self, handle):
        self.cred['handle'] = handle

    def set_appPW(self,appPW):
        self.cred['app_pwd'] = appPW

    def echo(self):
        return self.cred

    def json (self):
        print (json.dumps(self.cred))


    def get_did(self):

        handle_header = {
            'Accept': 'application/json'
        }
        URLset = BluUrlDict.bskyURLdict
        URL = URLset.get('Get_DID_from_Handle')
        handle = self._getHandle()

        payload =  {'handle': handle}

        r = requests.get(URL, headers=handle_header, params=payload)

        if r.status_code != 200:
            print ("Status Code", r.status_code)
            print ("Message", r.text)
            raise Exception("Status code other than 200 indicates a problem")

        elif r.status_code == 200:
            roughdid = r.text
            jsondid = json.loads(roughdid)
            did = jsondid.get('did')
            self.cred['DID'] = did
        else:
            print ("we are lost")

        return self.cred['DID']

    def myDID (self):
        return self.cred['DID']

    def myHandle(self):
        return self.cred['handle']

    def mySessionToken(self):
        return self.cred['session_token']

    def start_session(self):

        URL = BluUrlDict.bskyURLdict.get('Create_Session')

        content_info_header = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        prepayload = {
            'identifier':self.cred['DID'],
            'password': self.cred['app_pwd']
        }

        payload = json.dumps(prepayload)

        r = requests.post(URL, headers=content_info_header, data=payload)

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

        self.cred['session_token'] = tokens['session_token']
        self.cred['refresh_token'] = tokens['refresh_token']

        return self.cred

    def show_creds(self):
        return self.cred

    def get_sessT(self):
        return self.cred['session_token']

    def session_refresh(self):
        URL = BluUrlDict.bskyURLdict.get('Refresh_Session')
        refresh_token_header = {
            'Accept': 'application/json',
            'Authorization': 'Bearer ' + self.cred['refresh_token']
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

        self.cred['session_token'] = tokens['session_token']
        self.cred['refresh_token'] = tokens['refresh_token']

        return self.cred



