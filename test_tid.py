#!/bin/python

from SaxeBlueSkyPython import ZulkiBlueFlake
from SaxeBlueSkyPython.ZulkiBlueFlake import bsky_tid
from SaxeBlueSkyPython.ZulkiBlueFlake.bsky_tid import  bsky_convert2_b32, bsky_tid_obj

TID_raw64bit_int=124355544444333

thingo = bsky_convert2_b32 (128383883333)

print (thingo)

test_tid_int = bsky_tid_obj()
test_tid_int.print_time_info()
test_tid_int.print_time_info()
test_tid_int.print_time_info()
test_tid_int.print_time_info()
test_tid_int.print_time_info()






