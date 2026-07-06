import re
import easyocr

reader = easyocr.Reader(['en'])

def extract_text(plate_image):

    result = reader.readtext(plate_image)

    texts = [item[1] for item in result]

    full_text = "".join(texts).replace(" ", "")

    match = re.search(r'[A-Z]{2}[0-9]{2}[A-Z]{1,2}[0-9]{4}', full_text)

    if match:
        return match.group()

    return full_text