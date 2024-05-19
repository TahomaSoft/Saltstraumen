'''
Class for holding and working with bluesky media objects.
Will be inherited by the main class for bluesky objects/posts/entries.
This class to hold one media element per post (up to four per post).

Intention too is to simplfy the complexity of the main class for
bluesky post entries.
'''


Class BskyMediaItem:
    '''
    
    '''
    # Class variables

    ''' put templates here'''
    
    def __init__ (media_entry_material):

        self.orig_entry = media_entry_material
        self.tmp_entry = {}
        self.modi_entry = {}
        

    def print_self(self):
        print (json.dumps(self.XXX))
        return

    def vid_detect(self):
        return

    def vid_to_still(self):
        return

    def check_img_size(self):
        return

    def img_to_webp(self, stuff):
        return

    def shrink_webp(self, stuff):
        return
    
