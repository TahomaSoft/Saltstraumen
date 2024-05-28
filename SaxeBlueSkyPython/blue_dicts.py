import json
import itertools

class BluCredDict:
    credentials_dict = {
        'handle': 'static_text', 'DID':
        'static_text', 'app_pwd': 'semi-static_text', 'session_token':
        'ephemeral', 'refresh_token': 'ephemeral',
        'session_token_create_time': 'reserved',
        'refresh_token_create_time': 'reserved', 'session_token_expiration':
        'reserved', 'refresh_token_expiration': 'reserved',
        }

class BluHeaders:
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
    '''   '''    
    id_iter = itertools.count()
    
    def __init__ (self):

        self.id = next(self.id_iter)
        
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

        self.image_embed_intern_dict = {
            "embed": {
                "$type": "app.bsky.embed.images",
                "images" :[],
            },
            
            "labels" : {},
        }


        # repeat for 1-4 images
        self.image_detail_dict =  {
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

    def pr_info_min_p (self):
        '''Print basic main strcuture
        and derivitives'''
        
        print (json.dumps(self.min_p_dict))
        return

    def pr_info_im_emb_in(self):
        ''' Print image embed structure'''
        print (json.dumps(self.image_embed_intern_dict))
        return

    def pr_info_img_p(self):
        ''' Print image detail structure'''
        print (json.dumps(self.image_detail_dict))
        return

    def pr_info_lbl_p(self):
        '''Print image label structure'''
        print (json.dumps(self.image_label_dict))
        return

    def print_all(self):
        print (json.dumps(self.min_p_dict))
        print (json.dumps(self.image_embed_intern_dict))
        print (json.dumps(self.image_detail_dict))
        print (json.dumps(self.image_label_dict))
        return

    def add_embed2main (self):
        ''' Add embed structure to main structure'''
        self.min_p_dict['record'] |=self.image_embed_intern_dict
        return

    def add_ims2embed (self):
        '''Add image structure to embed structure'''
        self.image_embed_intern_dict['embed'] |= self.image_detail_dict
        
        return

    def add_labs2embed (self):
        ''' Add label structure to embed structure'''
        self.image_embed_intern_dict  |= self.image_label_dict
        return

    def add_ims2main (self):
        self.add_ims2embed()
        self.add_embed2main()
        return
    
    def add_labs2main(self):
        self.add_labs2embed()
        self.add_embed2main()
        return


    
    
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
        return

    def print_extern_dict(self):
        ''' print '''
        print (json.dumps(self.image_embed_extern_dict))
        return
    
    def print_image_detail_dict(self):
        ''' print '''
        print (json.dumps(self.image_detail_dict))
        return

    def print_image_label_dict(self):
        '''print '''
        print (json.dumps(self.image_label_dict))
        return
    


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
        return


class BluUrlDict:
    bskyURLdict = {
        'Get_DID_from_Handle': 'https://bsky.social/xrpc/com.atproto.identity.resolveHandle',
        'Create_Session': 'https://bsky.social/xrpc/com.atproto.server.createSession',
        'Refresh_Session': 'https://bsky.social/xrpc/com.atproto.server.refreshSession',
        'Blob_Up': 'https://bsky.social/xrpc/com.atproto.repo.uploadBlob',
        'Create_Record': 'https://bsky.social/xrpc/com.atproto.repo.createRecord',
        'Get_Author_Feed': 'https://bsky.social/xrpc/app.bsky.feed.getAuthorFeed',
        'Get_Actor_Feed': 'https://bsky.social/xrpc/app.bsky.feed.getActorFeeds',
        'Get_Home_Timeline': 'https://bsky.social/xrpc/app.bsky.feed.getTimeline'
      }

