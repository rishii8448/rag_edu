from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI
load_dotenv()

openai_client =OpenAI()

embedding =OpenAI()

embedding_model =OpenAIEmbeddings(
    model="text-embedding-3-large"
)