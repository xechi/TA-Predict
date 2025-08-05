from transformers import AutoModelForTokenClassification, AutoTokenizer, pipeline

# Load model NER IndoBERT
ner_model = AutoModelForTokenClassification.from_pretrained("cahya/bert-base-indonesian-NER")
ner_tokenizer = AutoTokenizer.from_pretrained("cahya/bert-base-indonesian-NER")
ner_pipeline = pipeline("ner", model=ner_model, tokenizer=ner_tokenizer, grouped_entities=True)

# Kata kunci: Tokoh, jabatan, dan lembaga pemerintah
ENTITY_KEYWORDS = [
    'Prabowo', 'Gibran', 'Prabowo Subianto', 'Gibran Rakabuming', 'Presiden', 'Wakil Presiden',
    'Kabinet Merah Putih', 'Menteri', 'Sekretariat Negara', 'Pemerintah', 'Pemerintahan',
    'Bappenas', 'DPR', 'MPR', 'DPRD' 'Bawaslu', 'KPU', 'Istana Negara', 'Kemenko',
    'Kementerian Dalam Negeri', 'Kementerian Luar Negeri', 'Kementerian Pertahanan',
    'Kementerian Komunikasi dan Informatika', 'Kementerian Hukum dan HAM', 'Kementerian Keuangan',
    'Kementerian Perindustrian', 'Kementerian Perdagangan', 'Kementerian Pertanian',
    'Kementerian Pendidikan', 'Kementerian Kesehatan', 'Kementerian Sosial',
    'Kementerian Ketenagakerjaan', 'Kementerian PUPR', 'Kementerian ESDM', 'Kementerian ATR',
    'Kementerian Koperasi', 'Kementerian Perhubungan', 'Kementerian Investasi',
    'Kementerian Pemuda dan Olahraga', 'Kementerian Lingkungan Hidup dan Kehutanan',
    'Kementerian Pariwisata dan Ekonomi Kreatif', 'Kementerian Agama',
    'Kementerian Desa, Pembangunan Daerah Tertinggal, dan Transmigrasi'
]

# Kata kunci: Program, kebijakan, dan isu strategis
POLICY_KEYWORDS = [
    'program makan siang gratis', 'program makan gratis', 'revolusi putih',
    'kartu indonesia sejahtera', 'kartu anak sekolah', 'kartu petani',
    'program bantuan langsung', 'subsidi pangan', 'ketahanan pangan', 'program pangan nasional',
    'swasembada pangan', 'transformasi digital pemerintah', 'hilirisasi', 'penguatan bumn',
    'ekonomi kerakyatan', 'kesejahteraan rakyat', 'pertumbuhan ekonomi nasional',
    'harga kebutuhan pokok', 'reformasi birokrasi', 'program perumahan rakyat',
    'anggaran belanja negara', 'kebijakan subsidi', 'kebijakan fiskal', 'kebijakan moneter',
    'kebijakan luar negeri bebas aktif', 'kebijakan pertahanan nasional',
    'kebijakan pendidikan vokasi', 'kebijakan industri nasional',
    'pengangguran', 'kemiskinan', 'pengentasan kemiskinan', 'kesenjangan sosial',
    'ketahanan energi', 'kedaulatan energi', 'kedaulatan pangan',
    'reformasi hukum', 'penegakan hukum', 'ham', 'keadilan sosial', 'korupsi',
    'omnibus law', 'cipta kerja', 'uu desa', 'perppu', 'aturan presiden',
    'visi misi presiden', 'rencana pembangunan jangka menengah nasional', 'rpjmn',
    'rencana kerja pemerintah', 'proyek strategis nasional', 'psn', 'instruksi presiden'
]

def is_relevant_to_prabowo_gibran(text: str) -> bool:
    """Cek apakah teks relevan dengan Prabowo-Gibran, entitas pemerintah, atau kebijakan nasional."""
    text_lower = text.lower()
    if any(keyword.lower() in text_lower for keyword in ENTITY_KEYWORDS + POLICY_KEYWORDS):
        return True

    ner_result = ner_pipeline(text)
    return any(
        entity.get("entity_group", "").lower() in {"org", "per", "loc"} and
        any(kw.lower() in entity.get("word", "").lower() for kw in ENTITY_KEYWORDS)
        for entity in ner_result
    )