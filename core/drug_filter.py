import os
import re
from rapidfuzz import process, fuzz

# ============================
# 1. Load database thuốc
# ============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DRUG_FILE = os.path.join(BASE_DIR, "drug_names.txt")


def load_drug_names():
    with open(DRUG_FILE, "r", encoding="utf-8") as f:
        return [line.strip().lower() for line in f if line.strip()]


DRUG_NAMES = load_drug_names()


# ============================
# 2. Clean keyword OCR
# ============================
def clean_text(text: str) -> str:
    text = text.lower()

    # bỏ liều lượng
    text = re.sub(r"\b\d+(mg|ml|g|mcg|iu)?\b", " ", text)

    # bỏ thời gian / ngày
    text = re.sub(r"\b\d{1,2}h\d{0,2}\b", " ", text)
    text = re.sub(r"\b\d{1,2}/\d{1,2}\b", " ", text)

    # bỏ ký tự đặc biệt
    text = re.sub(r"[^a-z\s]", " ", text)

    # gom khoảng trắng
    return re.sub(r"\s+", " ", text).strip()


# ============================
# 3. Tách token từ keyword
# ============================
def split_tokens(keyword: str):
    cleaned = clean_text(keyword)
    return cleaned.split()


# ============================
# 4. Heuristic: có vẻ là thuốc?
# ============================
def looks_like_drug(token: str) -> bool:
    if len(token) < 4:
        return False
    if token.isdigit():
        return False
    return True


# ============================
# 5. Filter chính
# ============================
def filter_drug_keywords(
    keywords,
    fuzzy_threshold=85
):

    results = []
    seen = set()

    for kw in keywords:
        tokens = split_tokens(kw)

        for token in tokens:
            if not looks_like_drug(token):
                continue

            # fuzzy match từng token
            match = process.extractOne(
                token,
                DRUG_NAMES,
                scorer=fuzz.ratio
            )

            if match:
                drug_name, score, _ = match

                # match tốt → dùng tên chuẩn
                if score >= fuzzy_threshold:
                    if drug_name not in seen:
                        results.append(drug_name)
                        seen.add(drug_name)
                    continue

            # không match nhưng token có nghĩa → vẫn giữ
            # if token not in seen:
            #     results.append(token)
            #     seen.add(token)

    return results
