from PIL import Image
from io import BytesIO

def metadata_check(image_bytes):
    try:
        image = Image.open(BytesIO(image_bytes))
        try:
            exif = image.getexif()
            if exif:
                return 20
            else:
                return 70
        except:
            return 70
    except:
        return 80