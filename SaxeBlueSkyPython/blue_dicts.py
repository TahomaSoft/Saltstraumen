'''
nitty gritty


3 june 2024 note to self:  rework grafting labels and images onto main.

'''
import copy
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


class BluPayload:
    '''Make Pylint Happy'''
    id_iter = itertools.count()

    def __init__ (self):

        self.i_id = next(self.id_iter)
        self.min_p_dict ={}
        self.image_embed_intern_dict = {}
        self.image_detail_dict = {}
        self.post_label_dict = {}
        self.draft_payload = {}
        self.image_drf_payload = {}

        # return

    def min_p_dict_load(self):
        '''Make Pylint Happy'''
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
                #'embed': 'add2here',
                #'labels': 'add2here',
            }
        }
        self.draft_payload = copy.deepcopy(self.min_p_dict)
        # return none
        # return self.min_p_dict

    def pr_drf_pload(self):
        '''Make Pylint Happy'''
        print (json.dumps({'print_item': 'Draft Payload'}))
        print (json.dumps(self.draft_payload))
        return

    def pr_img_drf_pload(self):
        '''Make Pylint Happy'''
        print (json.dumps({'print_item': 'Draft Image Payload'}))
        print (json.dumps(self.image_drf_payload))
        return

    # def add_skel(self):
        #  '''Make Pylint Happy'''
        #  j = self.min_p_dict_load()
        #  self.draft_payload.update(j)
        #  return

    def add_repo(self,text2add):
        '''Make Pylint Happy'''
        self.draft_payload['repo'] = text2add
        return

    def add_rkey(self,text2add):
        '''Make Pylint Happy'''
        self.draft_payload['rkey'] = text2add
        return

    def add_text(self,text2add):
        '''Make Pylint Happy'''
        self.draft_payload['record']['text'] = text2add
        return

    def add_create_time(self,time2add):
        '''Make Pylint Happy'''
        self.draft_payload['record']['createdAt']=time2add
        return

    def min_p_dict_zap(self):
        '''Make Pylint Happy'''
        self.min_p_dict = {}
        # return

    def image_embed_intern_dict_load(self):
        '''Make Pylint Happy'''
        self.image_embed_intern_dict = {
            'embed': {
                '$type': 'app.bsky.embed.images',
                'images' :[],
            },

            'labels': {
                '$type': 'com.atproto.label.defs#selfLabels',
                'values': [
                    {
                        'val': ''
                    }
                ]
            },

        }
        
        # t = copy.deepcopy (self.image_embed_intern_dict)
        # self.draft_payload['record'] |= t
        
        # return None

    def image_embed_intern_dict_zap(self):
        '''Make Pylint Happy'''
        self.image_embed_intern_dict = {}
        # return None

    def image_detail_dict_load(self, index):
        '''Make Pylint Happy'''
        self.image_detail_dict =  {  # can hold up to 4 images
            "images": [
                {
                    "alt": str(index),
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

        # self.image_embed_intern_dict_load()

        ### need to handle index > 0 here 
        a = copy.deepcopy(self.image_detail_dict)
        if index == 0:
            self.image_drf_payload |= a
            # print ('foo = ', index)
        elif index > 3:
            print (' index too high; only allow 4 images (0,1,2,3)')
        elif index > 0 and index <=3:
            # print ('foo = ', index)
            a = copy.deepcopy(self.image_detail_dict)
            t = self.image_drf_payload['images'].append(a['images'])
        # self.image_embed_intern_dict_load()

        # self.draft_payload |= self.image_detail_dict
        # return

    def image_detail_dict_zap(self):
        '''Make Pylint Happy'''
        self.image_detail_dict = {}
        # return

    def image_detail_exgest(self):
        '''Make Pylint Happy'''
        # self.image_detail_dict_load()
        a = self.image_detail_dict
        b = json.dumps(a)
        c = json.loads(b)
        return c

    def payload_exgest(self):
        '''Make Pylint Happy'''
        a = self.draft_payload
        b = json.dumps(a)
        c = json.loads(b)
        return c

    def post_label_dict_load(self):
        '''Make Pylint Happy'''
        # only one label per post with media
        self.post_label_dict = {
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

    def post_label_dict_zap(self):
        '''Make Pylint Happy'''
        self.post_label_dict = {}
        # return

    def DEPimage_label_dict_valadd(self, label2add):
        '''Make Pylint Happy'''
        self.post_label_dict['labels']['$type']['values']['val'] = label2add
        # return

    def payload_update(self, info2update):
        '''update all in payload. maybe deprecate'''
        # print (json.dumps({'print_item': 'info2update'}))
        # print ('info2update',json.dumps(info2update))
        self.draft_payload.update(info2update)
        return

    def fname_update(self,m_fixup,i):
        ''' update file names in image i '''

        self.draft_payload['embed']['images'][i]['image']['ref']['$link'] = \
            m_fixup
        return

    def metad_update(self,meta_fixup,i):
        ''' update metadata in image i
        meta_fixup looks like:

        neu_image_dict = {
            'height': 0,
            'width': 0,
            'mimeType': 'TBD',
            'size': 0
            }
        
        '''
        
        self.draft_payload['embed']['images'][i]['aspectRatio']['height'] = \
            meta_fixup['height']

        self.draft_payload['embed']['images'][i]['aspectRatio']['width'] = \
            meta_fixup['width']

        self.draft_payload['embed']['images'][i]['image']['mimeType']  =  \
            meta_fixup['mimeType']

        self.draft_payload['embed']['images'][i]['image']['size'] =  \
            meta_fixup['size']
        
        return

    def altt_update(self,alt_t_fixup,i):
        ''' update alt text in image i'''
        self.draft_payload['embed']['images'][i]['alt'] = alt_t_fixup
        return

    def add_cwarn_labels(self, warn2add='porn'):
        ''' update content label here
        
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

        Changing to porn as default; sexual seems to be being less restrictive than wanted;
        like sexually suggestive, without nudity
        Just using one value for now

        '''
        
        self.post_label_dict_load()
        # print (json.dumps({'printing':'post_label_dict'}))
        # print (json.dumps(self.post_label_dict))
               
        self.post_label_dict['labels']['values'][0]['val'] = warn2add
        self.add_post_labels2payload()
        return

    def add_post_labels2payload(self):
        self.draft_payload['labels']=self.post_label_dict['labels']
        return
    
    def pr_info_min_p (self):
        '''Print basic main strcuture
        and derivitives'''
        print (json.dumps({'print_item': 'self.min_p_dict'}))
        print (json.dumps(self.min_p_dict))
        # return

   

    def add_emb2draft_payload(self):
        '''check'''
        self.draft_payload |= self.image_drf_payload 
        return
    

    def DEPupdate_fnames(self,elem,fname):
        '''Make Pylint Happy'''
        # print (elem,fname)
        # print (self.draft_payload)

        #self.image_detail['images'][elem]['image']['ref']['$link']=fname[elem]
        return

    def add_img2embed(self):
        '''Make Pylint Happy'''
        self.image_embed_intern_dict_load()
        tmp_img_emb = copy.deepcopy(self.image_embed_intern_dict)
        # image_drf_payload already has image stubs
        tmp_img_p = copy.deepcopy(self.image_drf_payload)
        # graft image stubs onto imb embed
        # print (json.dumps(tmp_img_p))
        tmp_img_emb['embed']['images'] = tmp_img_p['images']
        self.image_drf_payload = {}
        self.image_drf_payload = tmp_img_emb
        return

    def init_add_media_fls(self,rawentry,num_media):
        '''
        Attach media files to emergent payload structure
        '''
        # print (json.dumps({'print_item': 'rawentry'}))
        # print (json.dumps(rawentry))

        for i in range (num_media):
            
            self.image_drf_payload['images'][i]['image']['mimeType'] \
                = rawentry['SetMediaElements'][i]['media_type']
            self.image_drf_payload['images'][i]['image']['size'] \
                = rawentry['SetMediaElements'][i]['media_size_calculated']
            self.image_drf_payload['images'][i]['image']['ref']['$link'] \
                = rawentry['SetMediaElements'][i]['localFilePath']
            # consider adding aspect ratio info here later
            # Need to readd them in fedixbsky step.
            
            # more image params?
        return 
               

    def pr_info_im_emb_in(self):
        ''' Print image embed structure'''
        print (json.dumps({'print_item': 'image_embed_intern_dict'}))
        print (json.dumps(self.image_embed_intern_dict))
        # return

    def pr_info_img_p(self):
        ''' Print image detail structure'''
        print (json.dumps({'print_item': 'image_detail_dict'}))
        print (json.dumps(self.image_detail_dict))
        # return

    def pr_info_lbl_p(self):
        '''Print image label structure'''
        print (json.dumps({'print_item': 'post_label_dict'}))
        print (json.dumps(self.post_label_dict))
        # return

    def my_id(self):
        '''Make Pylint Happy'''
        id_info = {
            'instance_id': self.i_id
            }
        return id_info

    def pr_my_id(self):
        '''Make Pylint Happy'''
        i=self.my_id()
        print (json.dumps({'print_item': 'self.my_id'}))
        print (json.dumps(i))

    def print_all(self):
        '''Make Pylint Happy'''
        print (json.dumps({'print_all_block': 'class BluPayload'}))
        self.pr_my_id()
        self.pr_info_min_p()
        self.pr_info_im_emb_in()
        self.pr_info_img_p()
        self.pr_info_lbl_p()
        self.pr_drf_pload()
        self.pr_img_drf_pload()
        # return

    # def add_embed2main (self):
        # self.min_p_dict['record']['embed'] |=self.image_embed_intern_dict
        # return

    # def add_ims2embed (self):
    # self.image_embed_intern_dict['embed'] |= self.image_detail_dict
    # return


    def DEPadd_labs2embed (self):
        ''' Add label structure to embed structure'''
        # self.image_embed_intern_dict  |= self.image_label_dict
        # return

    # def add_ims2main (self):
        # '''Make Pylint Happy'''
        # self.add_ims2embed()
        # self.add_embed2main()
        # return

    # def add_labs2main(self):
        # '''Make Pylint Happy'''
        # self.add_labs2embed()
        #self.add_embed2main()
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


# save example for later


'''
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

'''
