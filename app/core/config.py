BATCH_SIZE = 10000

READING_INDEX_NAME = "parsaqa_questions_003"
LOADING_INDEX_NAME = "parsaqa_questions_004"
THRESHOLDS = {
    "question.bge_search_vector": {"max": 0.89, "min": 0.74},
    "question.e5_search_vector": {"max": 0.99, "min": 0.88},
}

MERGING_KEYS = ["question.text.fa"]
MODEL_NAME = "gemma-3"
EMBEDDING_KEY = "question.e5_search_vector"
