'''
Class to work with building the payload for bluesky.
Lots of json and dict work

Last revised 7 June 2024.

Rewrite to simplify previous version upon confusion.
'''

import copy
import json
import itertools

class BluPostPayload:
    '''
    Class to build payload detail for bluesky posting
    Used for Create Record, blob upload and
    pulls in credential info.

    The general sequence, driven in bskypost_elemclass.py:

    * Create skeleton record structure
    * Fill in the fields for this basic structure, like repo did,
      rkey, main text, created time.
    * Write this to draft_payload

    Then, if media is to be added:
    * Add the embed stub to draft payload
    * Work up the images substructure needed for the number of media items
      (1-4). Add to image_drf_payload
    * Populate material in image_drf_payload
    * add to draft payload at embed stub

    Further, if media is present and labels need to be added:
    * add the label stub to draft payload
    * populate the label material in label_drf_payload
    * add label_drf_payload to draft_payload

    Then, focus shifts to bskypost_elemclass.py, bsky_mediamash_class.py,
    and bsky_media_funcs to update and transform media and its info as needed.
    Those units will use this class to make the changes needed to draft_payload.

    Once draft_payload is set, it will be copied to the main payload in
    bskyPost_elemclass for blobing and posting
    '''

    id_iter = itertools.count()

    def __init__(self):
        self.embed_frag = {
            'record': {
                'embed': {
                    '$type': 'app.bsky.embed.images',
                    'images': []
                }
            }
        }

        
        self.labels_frag = {
            'labels': {
                '$type': 'com.atproto.label.defs#selfLabels',
                'values': [
                    {
                        # 'val': 'porn/sexual/graphic-media/nudity'
                        'val': 'None'
                    }
                ]
            },
        }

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

        self.image_detail_dict = {'images':[]}
        self.i_id = next(self.id_iter)
        self.img_detail_tmp = {}
        self.draft_payload = {}
        self.img_drf_payload  = self.embed_frag['record'] 
        self.label_drf_payload = {}
        return None


    # create record structures

    # instance ID
    def my_id(self):
        '''Create Instance ID'''
        id_info = {
            'instance_id': self.i_id
        }
        return id_info

    
    # Create basic record structure
    def skel_payload_cr(self):
        '''
        Create minimum (non-image) record structure and copy to payload
        '''
        self.draft_payload=copy.deepcopy(self.min_p_dict)
        return copy.deepcopy(self.draft_payload)


    # Add stub for embed to draft payload
    # and create img_drf_payload with that same info

    def add_embed_stub(self):

        # Add Embed graft spot to draft payload
    
        self.draft_payload['record'] |= self.embed_frag['record']
        print (json.dumps(self.draft_payload))
        return copy.deepcopy (self.draft_payload)

    
    def image_detail_dict_init(self,items):

        '''
        Create image detail structure for 0 < n < 4 structures
        remember index is at 0
        '''

        if items < 1 or items > 4:
            print ('Value needs to be between 1 and 4, inclusive')
            return -1

        for i in range (items):
            img_detail_tmp =  {  # Solo here, can hold up to 4
                
                'alt': str(i),
                'aspectRatio': {
                    'height': 'integer',
                    'width': 'integer',
                },
                'image': {
                    '$type': 'blob',
                    'ref': {
                        '$link': 'string'
                    },
                    'mimeType': 'mimestring like: image/jpeg',
                    'size': 'integer'
                }
            }
            
            self.image_detail_dict['images'].append(img_detail_tmp)
            
        return copy.deepcopy(self.image_detail_dict)


    def attach_img_detail2payload(self):
        '''
        Graft image detail onto image embed structure
        Then merge embed stucture onto payload
        '''
        
        self.img_drf_payload['embed']['images'] = self.image_detail_dict['images']
        self.draft_payload['record']['embed'] |= self.img_drf_payload['embed']
        return copy.deepcopy(self.draft_payload)

    def attach_label_struct2payload(self):
        '''
        graft the basic labels info onto draft payload
        '''
        add_2_p = {
            'record': {
                'labels': 'add here'
            }
        }
        
        self.draft_payload['record'] |= add_2_p['record']
        self.draft_payload['record'] |= self.labels_frag
        return copy.deepcopy(self.draft_payload)

    def add_cwarn_labels (self, warn2add='porn'):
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
        self.draft_payload['record']['labels']['values'][0]['val'] = warn2add

        return copy.deepcopy(self.draft_payload)
    

    # Add content for basic (non-media) post

    def add_repo(self,text2add):
        '''Add Basic CID data'''
        self.draft_payload['repo'] = text2add
        return copy.deepcopy (self.draft_payload['repo'])

    def add_rkey(self,text2add):
        '''add record key computed'''
        self.draft_payload['rkey'] = text2add
        return copy.deepcopy (self.draft_payload['rkey'])

    def add_text(self,text2add):
        '''Make Pylint Happy'''
        self.draft_payload['record']['text'] = text2add
        return copy.deepcopy (self.draft_payload['record']['text'])

    def add_create_time(self,time2add):
        '''Make Pylint Happy'''
        self.draft_payload['record']['createdAt'] = time2add
        return copy.deepcopy(self.draft_payload['record']['createdAt'])


    # Add media content

    ## Inital Adds

    def init_add_media_fls(self,rawentry,num_media):
        '''
        Attach media files to emergent payload structure
        '''
       
        for i in range (num_media):
            
            self.draft_payload['record']['embed']['images'][i]['image']['mimeType'] \
                = rawentry['SetMediaElements'][i]['media_type']
            self.draft_payload['record']['embed']['images'][i]['image']['size'] \
                = rawentry['SetMediaElements'][i]['media_size_calculated']
            self.draft_payload['record']['embed']['images'][i]['image']['ref']['$link'] \
                = rawentry['SetMediaElements'][i]['localFilePath']

        return copy.deepcopy(self.draft_payload)

    ## Updates of data
    def fname_update(self,m_fixup,i):
        ''' update file names in image i '''
                
        self.draft_payload['record']['embed']['images'][i] \
            ['image']['ref']['$link'] = \
            m_fixup
        return

    def metad_update(self,meta_fixup,i):
        ''' update metadata in image i
               
        '''
        
        self.draft_payload['record']['embed']['images'][i]['aspectRatio']['height'] = \
            meta_fixup['height']
        
        self.draft_payload['record']['embed']['images'][i]['aspectRatio']['width'] = \
            meta_fixup['width']

        self.draft_payload['record']['embed']['images'][i]['image']['mimeType']  =  \
            meta_fixup['mimeType']

        self.draft_payload['record']['embed']['images'][i]['image']['size'] =  \
            meta_fixup['size']
        
        return

    def altt_update(self,alt_t_fixup,i):
        ''' update alt text in image i'''
        self.draft_payload['record']['embed']['images'][i]['alt'] = alt_t_fixup
        return


    # Export Data
    def payload_exgest(self):
        '''Make Pylint Happy'''
        a = self.draft_payload
        b = json.dumps(a)
        c = json.loads(b)
        return c


    
    # Diagonstic printing


    def pr_my_id(self):
        '''Print iterator'''
        i=self.my_id()
        print (json.dumps({'print_item': 'self.my_id'}))
        print (json.dumps(i))
        return None

    def pr_drf_pload(self):
        '''Print draft payload contents'''
        print (json.dumps({'print_item': 'Draft Payload'}))
        print (json.dumps(self.draft_payload))
        return None

    def pr_img_drf_pload(self):
        '''Print draft image payload contants'''
        print (json.dumps({'print_item': 'Draft Image Payload'}))
        print (json.dumps(self.img_drf_payload))
        return None

    def pr_img_detail(self):
        ''' Print working version of image detail record '''
        print (json.dumps({'print_item': 'Draft Image Detail'}))
        print (json.dumps(self.image_detail_dict))
        return None

    def pr_label_drf_pload(self):
        '''Print draft image payload contants'''
        print (json.dumps({'print_item': 'Draft label Payload'}))
        print (json.dumps(self.label_drf_payload))
        return None


    def print_all(self):
        print (json.dumps({'print_item_block': 'Print All Block'}))
        self.pr_my_id()
        self.pr_drf_pload()
        self.pr_img_drf_pload()
        self.pr_img_detail()
        self.pr_label_drf_pload()
        return None
