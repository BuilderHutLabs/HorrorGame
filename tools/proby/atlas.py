# składa atlas masek z gotowych pól (bez malowania)
import os,sys;sys.path.insert(0,'/home/user/ostatki/tools');sys.argv=['maski.py','-']
import re
s=open('/home/user/ostatki/tools/maski.py').read()
a=s.index("if __name__=='__main__':");body=s[a:]
i=body.index("    al=np.ones((MH,MW,3)")
exec(compile(s[:a],'maski','exec'));import etc
from PIL import Image
D='/home/user/w/mask/'
import textwrap
exec(textwrap.dedent(body[i:]))
