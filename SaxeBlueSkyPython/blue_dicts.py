import json
import itertools

class BluCredDict:
    '''
    Basic user credentials for
    bsky
    '''
    credentials_dict = {
        'handle': 'static_text', 'DID':
        'static_text', 'app_pwd': 'semi-static_text', 'session_token':
        'ephemeral', 'refresh_token': 'ephemeral',
        'session_token_create_time': 'reserved',
        'refresh_token_create_time': 'reserved', 'session_token_expiration':
        'reserved', 'refresh_token_expiration': 'reserved',
        }

class BluHeaders:
    '''Make Pylint Happy'''
    post_h_template = {
       'Content-Type': 'application/json',
       'Accept': 'application/json',
       'Authorization': 'Bearer <TOKEN>',
    }

    blob_h_template = {
        'Content-Type': '*/*',
        'Accept': 'application/json',
        'Authorization': 'Bearer <TOKEN>',
    }


class BluPayload:
    '''Make Pylint Happy'''
    id_iter = itertools.count()

    def __init__ (self):

        self.i_id = next(self.id_iter)
        self.min_p_dict ={}
        self.image_embed_intern_dict = {}
        self.image_detail_dict = {}
        self.image_label_dict = {}
        self.draft_payload = {}
        self.image_drf_payload = {}
        
        # return

    def min_p_dict_load(self):

        self.min_p_dict = {
            'repo': 'DID_credentials',
            'collection': 'app.bsky.feed.post',
            'rkey': 'string', # need a unique key here for each post
            # 'validate': bool (False),
            'record': {
                'text' : 'text2post',
                'createdAt': 'now-time',
                '$type': 'app.bsky.feed.post',
                'langs': ['en'],
                'embed': 'add2here',
            }
        }

        return self.min_p_dict

    def pr_drf_pload(self):
        print (json.dumps(self.draft_payload))
        return
    
    def add_skel(self):
        j = self.min_p_dict_load()
        self.draft_payload.update(j)
        return

    def add_repo(self,text2add):
        self.draft_payload['repo'] = text2add
        return
    
    def add_rkey(self,text2add):
        self.draft_payload['rkey'] = text2add
        return

    def add_text(self,text2add):
        self.draft_payload['record']['text'] = text2add
        return

    def add_create_time(self,time2add):
        self.draft_payload['record']['createdAt']=time2add
        return
    

    def min_p_dict_zap(self):
        self.min_p_dict = {}
        # return

    def image_embed_intern_dict_load(self):
        self.image_embed_intern_dict = {
            "embed": {
                "$type": "app.bsky.embed.images",
                "images" :[],
            },

            "labels" : {},
        }
        self.draft_payload |= self.image_embed_intern_dict
        print (json.dumps(self.draft_payload))
        
        # self.image_drf_payload = self.image_embed_intern_dict
        # return

    def image_embed_intern_dict_zap(self):
        self.image_embed_intern_dict = {}
        # return

    def image_detail_dict_load(self):
        self.image_detail_dict =  {  # can hold up to 4 images
            "images": [
                {
                    "alt": "Photo One",
                    "aspectRatio": {
                        "height": 'integer',
                        "width": 'integer',
                    },
                    "image": {
                        "$type": "blob",
                        "ref": {
                            "$link": "string"
                        },
                        "mimeType": "mimestring like: image/jpeg",
                        "size": 'integer'
                    }
                },
            ]
        }
        self.image_embed_intern_dict_load()
        self.draft_payload |= self.image_detail_dict
        # return

    def image_detail_dict_zap(self):
        self.image_detail_dict = {}
        # return

    def image_detail_exgest(self):
        # self.image_detail_dict_load()
        a = self.image_detail_dict
        b = json.dumps(a)
        c = json.loads(b)
        return c

    def payload_exgest(self):
        a = self.draft_payload
        b = json.dumps(a)
        c = json.loads(b)
        return c

    def image_label_dict_load(self):

        # only one label per post with media
        self.image_label_dict = {
            "labels": {
                "$type": "com.atproto.label.defs#selfLabels",
                "values": [
                    {
                        "val": "porn/sexual/graphic-media/nudity"
                    }
                ]
            },
        }

        # return

    def image_label_dict_zap(self):
        self.image_label_dict = {}
        # return

    def image_label_dict_valadd(self, label2add):
        self.image_label_dict['labels']['$type']['values']['val'] = label2add
        # return

        def payload_update(self, info2update):
            self.draft_payload.update(info2update)
            return

    def pr_info_min_p (self):
        '''Print basic main strcuture
        and derivitives'''

        print (json.dumps(self.min_p_dict))
        # return

    def add_cwarn(self,warn2add):
        print(warn2add)
        return

    def update_fnames(self,elem,fname):
        print (fname)
        print (self.draft_payload)
        
        # self.image_detail['images'][j]['image']['ref']['$link']=new_fnames[j]
        return
    
    def add_another_img(self):
        return

    def pr_info_im_emb_in(self):
        ''' Print image embed structure'''
        print (json.dumps(self.image_embed_intern_dict))
        # return

    def pr_info_img_p(self):
        ''' Print image detail structure'''
        print (json.dumps(self.image_detail_dict))
        # return

    def pr_info_lbl_p(self):
        '''Print image label structure'''
        print (json.dumps(self.image_label_dict))
        # return

    def my_id(self):
        id_info = {
            'instance_id': self.i_id
            }
        return id_info

    def print_my_id(self):
        i=self.my_id()
        print (json.dumps(i))

    def print_all(self):
        self.print_my_id()
        self.pr_info_min_p()
        self.pr_info_im_emb_in()
        self.pr_info_img_p()
        self.pr_info_lbl_p()
        # return

    def add_embed2main (self):
        ''' Add embed structure to main structure'''
        self.min_p_dict['record'] |=self.image_embed_intern_dict
        # return

    def add_ims2embed (self):
        '''Add image structure to embed structure'''
        self.image_embed_intern_dict['embed'] |= self.image_detail_dict
        # return


    def add_labs2embed (self):
        ''' Add label structure to embed structure'''
        self.image_embed_intern_dict  |= self.image_label_dict
        # return

    def add_ims2main (self):
        self.add_ims2embed()
        self.add_embed2main()
        # return

    def add_labs2main(self):
        self.add_labs2embed()
        self.add_embed2main()
        # return




class DEPROBluPayload:
    post_minpayload_t =  {
        'repo': 'DID_credentials',
        'collection': 'app.bsky.feed.post',
        'rkey': 'string', # need a unique key here for each post
        # 'validate': bool (False),
        'record': {
            'text' : 'text2post',
            'createdAt': 'now-time',
            '$type': 'app.bsky.feed.post',
            'langs': ['en'],
        }
    }

    # blob_upload_payload = image file handle only?



class DEPOBluImgEmb:
    image_embed_intern_dict = {
      "embed": {
        "$type": "app.bsky.embed.images",
          "images" :[],
      },
        "labels" : {},
    }

    image_embed_extern_dict = {
      "embed": {
        "$type": "app.bsky.embed.external",
        "external": {
          "description": "",
          "thumb": {
            "$type": "blob",
            "ref": {
              "$link": "ba"
            },
            "mimeType": "image/jpeg",
            "size": 390395
          },
          "title": "The Cathedral and the Bazaar - Wikipedia",
          "uri": "https://en.wikipedia.org/wiki/The_Cathedral_and_the_Bazaar"
        }
      },
    }


    # repeat for 1-4 images
    image_detail_dict =  {
      "images": [
        {
          "alt": "Photo One",
          "aspectRatio": {
            "height": 'integer',
            "width": 'integer',
          },
          "image": {
            "$type": "blob",
            "ref": {
              "$link": "string"
            },
            "mimeType": "mimestring like: image/jpeg",
            "size": 'integer'
          }
        },
      ]
    }



    # only one label per post with media
    image_label_dict = {
      "labels": {
        "$type": "com.atproto.label.defs#selfLabels",
        "values": [
          {
            "val": "porn/sexual/graphic-media/nudity"
          }
        ]
      },
    }

    def print_intern_dict(self):
        ''' print '''
        print (json.dumps(self.image_embed_intern_dict))
        # return

    def print_extern_dict(self):
        ''' print '''
        print (json.dumps(self.image_embed_extern_dict))
        # return

    def print_image_detail_dict(self):
        ''' print '''
        print (json.dumps(self.image_detail_dict))
        # return

    def print_image_label_dict(self):
        '''print '''
        print (json.dumps(self.image_label_dict))
        # return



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
