import io
from django.core.files.base import ContentFile
from PIL import Image as PILImage


def compress_image(upload, max_width=1200, quality=82):
    """
    Resize (if wider than max_width) and re-encode as JPEG at the given quality.
    Returns a ContentFile ready to be assigned back to an ImageField.
    """
    img = PILImage.open(upload)
    if img.mode in ('RGBA', 'P', 'LA'):
        img = img.convert('RGB')
    if img.width > max_width:
        h = int(img.height * max_width / img.width)
        img = img.resize((max_width, h), PILImage.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format='JPEG', quality=quality, optimize=True)
    buf.seek(0)
    name = upload.name.rsplit('.', 1)[0] + '.jpg'
    return ContentFile(buf.read(), name=name)
