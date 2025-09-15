from pinecone import Pinecone, ServerlessSpec
from openai import OpenAI
from dotenv import load_dotenv
from logic.tools.variables import MODEL_EMBEDDINGS, PINECONE_INDEX
from data.faqs_data import FAQS

import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENV")

client = OpenAI(api_key=OPENAI_API_KEY)
pc = Pinecone(api_key=PINECONE_API_KEY)

index_name = PINECONE_INDEX


def validate_index():
    if index_name not in pc.list_indexes().names():
        pc.create_index(
            name=index_name,
            dimension=1536,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region=PINECONE_ENV),
        )
    else:
        print(f"Índice '{index_name}' ya existe.")


def generate_embeddings():
    index = pc.Index(index_name)
    vectors = []

    try:
        for faq in FAQS:
            response = client.embeddings.create(
                input=faq["text"], model=MODEL_EMBEDDINGS
            )
            vector = response.data[0].embedding
            vectors.append(
                (faq["id"], vector, {**faq["metadata"], "text": faq["text"]})
            )

        index.upsert(vectors=vectors)
        print("Carga completada.")

    except Exception as e:
        print(f"Error: {e}")


def search_vectors(query: str, openai_client=client):
    try:
        index = pc.Index(index_name)
        clean_query = query.lower().strip()

        query_embedding = openai_client.embeddings.create(
            input=clean_query, model=MODEL_EMBEDDINGS
        )

        if query_embedding.data:
            query_vector = query_embedding.data[0].embedding
            result = index.query(vector=query_vector, top_k=3, include_metadata=True)

            if result.matches and result.matches[0].score > 0.7:
                matches = [match.metadata for match in result.matches]
                return matches
        else:
            return []

    except Exception as e:
        print(f"Error during search: {e}")
        return []


# if __name__ == "__main__":
#    # generate_embeddings()
#  search_vectors("como puedo resetear mi contraseña?")
