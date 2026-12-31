"""rgba.py <thư mục .rgba> <ra> <tên>...: ảnh chụp thô của máy ảo thành PNG."""
import sys
from PIL import Image
for n in sys.argv[3:]: Image.frombytes('RGBA', (1280, 720), open(f'{sys.argv[1]}/{n}.rgba', 'rb').read()).convert('RGB').save(f'{sys.argv[2]}/{n}.png')
