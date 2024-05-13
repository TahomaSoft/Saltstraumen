import json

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
        'Content-Type': 'Blobs Mime Type',
        'Accept': 'application/json',
        'Authorization': 'Bearer <TOKEN>',
    }


class BluPayload:
    post_minpayload_t =  {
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

    # blob_upload_payload = image file handle only?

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


class BluImgEmb:
    image_embed_intern_dict = {
      "embed": {
        "$type": "app.bsky.embed.images",
        "images" :[]
      }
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
            "val": "sexual/suggestive/nudity"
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
    

    
class BluPost:
    simple_p_template = {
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
            # 'embed':{}
        }
    }

    def print_pplate(self):
        '''print'''
        print (json.dumps(self.simple_p_template))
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


class BluPostElements(BluFacets,BluPost,BluPayload,BluImgEmb):
    '''Inheritance rollup for post payload'''

    def muytest(self):
        self.print_facets()
        return
