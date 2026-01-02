from keybert import KeyBERT
from sentence_transformers import SentenceTransformer

# Load model 1 lần
_model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")
_kw_model = KeyBERT(model=_model)

STOP_WORDS_VN = [
    "bệnh", "benh", "viện", "vien", "khoa", "kham", "khám",
    "hoan", "my", "hoanmy", "benhvien", "BHYT",
    "dia", "chỉ", "diachi", "gioi", "tinh", "tuoi",
    "ngay", "ngày", "tháng", "nam", "năm", "sàng",
    "sang", "chiều", "chieu", "sáng", "tp",
    "vien", "viên", "thanhpho", "ăn",
    "xa", "huyen", "tinh", "xa", "thon",
    "so", "cmnd", "bhyt", "chẩn", "đoán", "chan", "doan",
    "điện", "thoại", "dien", "thoai",
    "lan", "lần", "uống", "uong", "uông", "làn",
    "sdt", "kg", "ml", "lit", "mg",
    "bs", "bs.", "bac", "si", "bsck"
]


def chunk_text_by_words(text, max_words=150, overlap=30):
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + max_words
        chunks.append(" ".join(words[start:end]))
        start = max(end - overlap, 0)

    return chunks


def extract_drug_keywords(text):
    chunks = chunk_text_by_words(text, max_words=120, overlap=20)

    all_keywords = []

    for chunk in chunks:
        keywords = _kw_model.extract_keywords(
            chunk,
            keyphrase_ngram_range=(1, 2),
            top_n=20,
            use_mmr=True,
            stop_words=STOP_WORDS_VN
        )
        all_keywords.extend(keywords)

    return [kw for kw, score in all_keywords]
