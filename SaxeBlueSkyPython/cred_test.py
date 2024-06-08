#!/usr/bin/python

'''
self note: might be ses token missing
'''

import json
import requests
from saxeblue_cred import BskyCredentials
from bskypost_elemclass import BskyPostItem

bc_test = BskyCredentials()

bc_test.printCred()



bc_test.set_handle('blog.tahoma.com')
bc_test.set_appPW('rvuh-ti2m-bvyv-pfvw')
bc_test.get_did()
bc_test.printCred()

bc_test.start_session()
bc_test.printCred()

test_jsons0 = {
  "repo": "did:plc:jingrezur5i424n2qzvw4qvj",
  "collection": "app.bsky.feed.post",
  "rkey": "22jcbt2gvi7zy",
  "record": {
    "text": "<via:  >\nTesting\n",
    "createdAt": "2024-06-08T13:22:38.563355Z",
    "$type": "app.bsky.feed.post",
    "langs": [
      "en"
    ],
    "labels": {
      "$type": "com.atproto.label.defs#selfLabels",
      "values": [
        {
          "val": ""
        }
      ]
    }
  }
}

test_jsons1 = {"repo": "did:plc:jingrezur5i424n2qzvw4qvj", "collection": "app.bsky.feed.post", "rkey": "22jcbup5vbbrr", "validate": "true", "record": {"text": "<via: https://puget.social/@erik/111626790074755505>\nThe world.\n", "createdAt": "2024-06-08T14:56:59.173285Z", "$type": "app.bsky.feed.post", "langs": ["en"]}}


bpi = BskyPostItem (bc_test,'foo')
# bpi.payload_entry=test_jsons0
bpi.createRecord_header()
print ()
print ()

print(bpi.header_entry)

#print (bpi.payload_entry)
# bpi.post_the_post()

