import cv2
from doctr.models import ocr_predictor

def ocr_image_to_text(image_path):
    ocr_model = ocr_predictor(
        det_arch='db_resnet50',
        reco_arch='crnn_vgg16_bn',
        pretrained=True
    )
    """
    OCR ảnh → trả về text 1 dòng
    """
    img = cv2.imread(image_path)
    if img is None:
        return ""

    result = ocr_model([img])

    words = []
    for page in result.pages:
        for block in page.blocks:
            for line in block.lines:
                for word in line.words:
                    words.append(word.value)

    return " ".join(words)
