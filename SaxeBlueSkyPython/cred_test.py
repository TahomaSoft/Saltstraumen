#!/usr/bin/python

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


test_jsons = {"repo": "did:plc:jingrezur5i424n2qzvw4qvj", "collection": "app.bsky.feed.post", "rkey": "22jcbup5vbbrr", "validate": "true", "record": {"text": "<via: https://puget.social/@erik/111626790074755505>\nThe world.\n", "createdAt": "2024-06-08T14:56:59.173285Z", "$type": "app.bsky.feed.post", "langs": ["en"]}}

bpi = BskyPostItem (bc_test,'foo')
bpi.payload_entry=test_jsons

print (bpi.payload_entry)

