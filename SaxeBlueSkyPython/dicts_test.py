#!/usr/bin/python
''' Create this tester'''
import json
from blue_payload import BluPostPayload



bp = BluPostPayload()

bp.skel_payload_cr()
bp.add_embed_stub()



c = bp.image_detail_dict_init(4)

# print (json.dumps(c))

bp.attach_img_detail2payload()
bp.attach_label_struct2payload()

bp.print_all()




