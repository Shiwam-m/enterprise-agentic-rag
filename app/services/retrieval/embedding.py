# write all slills that are written -> In this project bcj -> Letter if you want to make a chatbot then -> Give the prompt and get the [([CODE])]

# _function is use for maine GPT se pada tha i don't know why but padda the revison must hai and the flow..
# - logfire bhi pad lena only yek tetorial to hai sala,



import time 
import logfire 
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

from app.config import settings



# embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")
# vector = embeddings.embed_query("hello, world!")
# print(f"Embedding dimensions: {len(vector)}")
# print(vector[:5])


BATCH_SIZE = 50 
_GEMINI_DIM = 3072
_FALLBACK_DIM = 768    # all-mpnet-base-v2 -> This is the percular dimention ..


_active_model = None 
_model_type: str | None = None   # "gemini" or "fallback"


def _probe_gemini():
    """ Try one embed cal to varify Gemini is rachable. Retuens model or None.
        - Health call to the gemini embeddings model. """ 
    try: 
        model = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview", google_api_key=settings.GEMINI_API_KEY)
        model.embed_query("probe")
        logfire.info("Gemini embeddings ready (gemini-embedding-2-preview, 3072-dim).")
        return model 
    except Exception as e: 
        logfire.warning(f"Gemini prob failed: {e}. will use sentence-transformers fallback.")
        return None 


def _load_fallback():
    " Load the fallback model."
    from sentence_transformers import SentenceTransformer
    logfire.info("Loading sentence-transformer fallback (all-mpnet-base-v2, 768-dim).")
    return SentenceTransformer("all-mpnet-base-v2")


def _init():
    global _active_model, _model_type 

    if _active_model is not None: 
        return 

    gemini = _probe_gemini()
    if gemini :
        _active_model = gemini
        _model_type = "gemini"
    else:
        _active_model = _load_fallback()
        _model_type = "load_fallback"


def get_embedding_dim() -> int:
    """ Return the vector dimention for the active model. call after __init__(). """
    _init()
    return _GEMINI_DIM if _model_type == "gemini" else _FALLBACK_DIM


def _embed_batch(batch:list[str]) -> list[list[float]]:
    if _model_type == "gemini":
        for attempt in range(4):
            try:
                return _active_model.embed_documents(batch)
            except Exception as e: 
                err = str(e).lower()
                print(err)
                is_rate_limit = any(x in err for x in ("429", "rate", "quota", "resource_exhausted"))
                if is_rate_limit and attempt < 3:
                    wait = 2**attempt 
                    logfire.warning(
                        f"Gemini rate limit hit - retrying in {wait}s"
                        f"(attempt {attempt + 1} / 4)."
                    )
                    time.sleep(wait)
                else: 
                    logfire.error(f"Gemini embedding failed {e}")
                    raise 
        raise RuntimeError("Gemini rate limit persisted after 4 attempt")
    else:   
        return _active_model.encode(batch, show_progress_bar=False).tolist()


# That means we can embed the use query that they are give the query during the asking question to the LLM 
def embed_query(query: str) -> list[float]:
    _init()
    if _model_type == "gemini":
        return _active_model.embed_query(query)
    return _active_model.encode([query])[0].tolist() 



# Utiliy sunctin
# why there is an multiple lists i am getting confused ???
def embed_texts(texts: list[str]) -> list[list[float]]:
    _init()
    all_embeddings: list[list[float]] = []
    for i in range(0, len(texts), BATCH_SIZE):
        batch = texts[i: i + BATCH_SIZE]
        with logfire.span("Embed batch", model=_model_type, strat=i, size=len(batch)):
            all_embeddings.extend(_embed_batch(batch))

    return all_embeddings 








# DO One thing at a time -> so that for good grap -> In office office work 
# -> Code wrie and understand deeply 
# -> Home learn only.












# In time : Wed 14-10-2026 09:40:14
# Out time :Wed 14-10-2026 01:07:44
