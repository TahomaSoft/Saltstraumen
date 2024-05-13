''' Fed Feed Entry Functions '''
from SaxeBlueSkyPython import ticktocktime # import tuple_time2unix
from SaxeBlueSkyPython.ticktocktime import tuple_time2unix, tuple_time2iso

def check_entry2pub (fedientry,reftime):
    '''docstring here '''
    
        
    ptime = fedientry.get('published_parsed')
    utime = tuple_time2unix(ptime)
    # print ('reftime: ', reftime)
    # print ('utime: ', utime)
    if utime > reftime:
        return bool(True)
    elif utime < reftime:
        return bool (False)
    elif utime==reftime:
        return bool(True)
    else:
        print ('we are lost')
    return -9

