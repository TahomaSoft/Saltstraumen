#!/usr/bin/python
''' Create this tester'''
import json
from blue_dicts import BluHeaders, BluPayload, BluCredDict


bp= BluPayload()




c = bp.image_detail_dict_init(3)

# print (json.dumps(c))


bp.add_img2embed()

print ()
print ()
bp.post_label_dict_detail_add()

