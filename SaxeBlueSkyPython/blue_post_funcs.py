import requests
import json
from . import blue_dicts
from . blue_dicts import BluUrlDict, BluHeaders

def blob_prep_upload(num_media,p_load,session_token):
    entry=p_load['record']['embed']['images']
    blobs=num_media
    i_url = BluUrlDict()
    URL = i_url.blob_url()
    b_links = []
                                
                
    for i in range(blobs):
        # Loop over blobs
        image_mime_type = entry[i]['image']['mimeType']
        # note that right now, entry contains local file path.
        # Will be updated by blob upload with bsky atproto link
        image_file_path = entry[i]['image']['ref']['$link'] 


        blob_header = uploadBlob_header(image_mime_type,session_token)
        bluebloblink = blob_upload(blob_header,URL,image_file_path)
        b_links.append(bluebloblink)

    return b_links

def blob_upload(blob_header, URL, image_path):
    '''
    Upload the blob with preformatted header and other info

    '''
    with open (image_path, "rb") as imagefile:
        blob_bytes = imagefile.read()

        # this size limit is specified in the app.bsky.embed.images lexicon
        if len(blob_bytes) > 976550:
            raise Exception (
                "image file size too large. 976.56KB maximum, got: ", {len(blob_bytes)}
            )

    r = requests.post(URL, headers=blob_header, data=blob_bytes)
    if r.status_code != 200:
        print ("Blob upload class method")
        print ("Status Code", r.status_code)
        print ("Message", r.text)
        print ("Header: ")
        print (json.dumps(blob_header))
        print ("Payload: ")
        # print (blob_payload)

        raise Exception("Status code other than 200 indicates a problem")

    elif r.status_code == 200:
        j = json.loads(r.text)
        b = j.get('blob')
        ref = b.get('ref')
        bsky_link = ref.get('$link')

        print ('blob up!')

    return bsky_link

def uploadBlob_header(blobMimeType,session_token):
    # Will need to be followed by create record header op
    bh = BluHeaders()
    blob_header_entry = bh.blob_h_template
    # update header with blob mime type
    blob_header_entry['Content-Type'] = blobMimeType
    # blob_header_entry['Content-Type'] = '*/*'

    blob_header_entry['Authorization'] = 'Bearer ' + session_token
    return blob_header_entry
