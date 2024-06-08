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

def create_post_record_header(session_token):
    bh=BluHeaders()
    post_header_entry = bh.post_h_template
    #jibberish = 'eyJhbGciOiJFUzI1NksifQ.eyJzY29wZSI6ImNvbS5hdHByb3RvLmFwcFBhc3MiLCJzdWIiOiJkaWQ6cGxjOmppbmdyZXp1cjVpNDI0bjJxenZ3NHF2aiIsImlhdCI6MTcxNzg2NjAzNiwiZXhwIjoxNzE3ODczMjM2LCJhdWQiOiJkaWQ6d2ViOmJsZXdpdC51cy13ZXN0Lmhvc3QuYnNreS5uZXR3b3JrIn0.KGnXKRPKyERtfc8kmaHg6m-JyJlvV31FX5QPZS5Oio-QzRg_0diHYG4EW8ukKVZztljH9qcU_epmktv48_hHQw'
    post_header_entry['Authorization'] = 'Bearer ' + session_token
    return post_header_entry
    


def post_the_post(post_header, post_payload):
    payload = json.dumps (post_payload)
    print (json.dumps({'payload':'****** PAYLOAD ******'}))
    print (payload)
    i_url = BluUrlDict()
    URL=i_url.create_sess_url()

    r = requests.post(URL,headers=post_header_entry,data=payload)
        
                
    if r.status_code != 200:
        print (json.dumps({'Not Suceesful post':'****** eroor ******'}))
        
        print (json.dumps({"status":"post_the_post class method"}))
        print (json.dumps({"Status_Code": r.status_code}))
        print (json.dumps({"Message": r.text}))
        print (json.dumps({"Header":post_header_entry}))
        print (json.dumps({"Payload": "next line"}))
        print (payload)
        
        # raise Exception("Status code other than 200 indicates a problem")
        
    else:
        print (json.dumps ({'Status':'post success!'}))
        print (json.dumps({}))
        print (json.dumps({"r_is":'ok'}))
        print (json.dumps({"status":"post_the_post class method"}))
        print (json.dumps({"Status_Code": r.status_code}))
        print (json.dumps({"Message": r.text}))
        print (json.dumps({"Header":post_header_entry}))
        print (json.dumps({"Payload": "next line"}))
        print (payload)
            
        return r

