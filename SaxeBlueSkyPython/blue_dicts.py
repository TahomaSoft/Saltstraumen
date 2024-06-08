'''
Smaller classes for handling bluesky data structures.

Move big messy payload class to own file and then re-write

Date: 7 June 2024


'''
import json


class BluCredDict:
    '''
    Basic user credentials for
    bsky
    '''
    def __init__ (self):
        
        credentials_dict = {
            'handle': 'static_text', 'DID':
            'static_text', 'app_pwd': 'semi-static_text', 'session_token':
            'ephemeral', 'refresh_token': 'ephemeral',
            'session_token_create_time': 'reserved',
            'refresh_token_create_time': 'reserved', 'session_token_expiration':
            'reserved', 'refresh_token_expiration': 'reserved',
        }

        return None

class BluHeaders:
    '''Make Pylint Happy'''

    def __init__ (self):

        self.post_h_template = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'Bearer <TOKEN>',
        }

        self.blob_h_template = {
            'Content-Type': '*/*',
            'Accept': 'application/json',
            'Authorization': 'Bearer <TOKEN>',
        }



class BluFacets:
    facets_frag_dict = {
        "facets": [
            {
                "features": [
                    {
                        "$type": "app.bsky.richtext.facet#link",
                        "uri": "https://en.wikipedia.org/wiki/The_Cathedral_and_the_Bazaar"
                    }
                ],
                "index": {
                    "byteEnd": 114,
                    "byteStart": 82
                }
            }
        ],
    }

    def print_facets(self):
        '''print'''
        print (json.dumps(self.facets_frag_dict))
        # return


class BluUrlDict:

    def __init__ (self):
        self.base = 'https://bsky.social/xrpc/'
        self.bskyURLdict = {
            'Get_DID_from_Handle': self.base + 'com.atproto.identity.resolveHandle',
            'Create_Session': self.base +'com.atproto.server.createSession',
            'Refresh_Session': self.base + 'com.atproto.server.refreshSession',
            'Blob_Up': self.base + 'com.atproto.repo.uploadBlob',
            'Create_Record': self.base + 'com.atproto.repo.createRecord',
            'Get_Author_Feed': self.base + 'app.bsky.feed.getAuthorFeed',
            'Get_Actor_Feed': self.base + 'app.bsky.feed.getActorFeeds',
            'Get_Home_Timeline': self.base + 'app.bsky.feed.getTimeline'
        }

        # pass


    def did_url (self):
        return self.bskyURLdict.get('Get_DID_from_Handle')

    def create_sess_url (self):
        return self.bskyURLdict.get('Create_Session')

    def refresh_sess_url (self):
        return self.bskyURLdict.get('Refresh_Session')

    def blob_url (self):
        return self.bskyURLdict.get('Blob_Up')

    def create_rec_url (self):
        return self.bskyURLdict.get('Create_Record')

    def auth_feed_url (self):
        return self.bskyURLdict.get('Get_Author_Feed')

    def actor_feed_url (self):
        return self.bskyURLdict.get('Get_Actor_Feed')

    def home_timeline_url (self):
        return self.bskyURLdict.get('Get_Home_Timeline')

    def print_self(self):
        print (json.dumps(self.bskyURLdict))
        # return
# end


