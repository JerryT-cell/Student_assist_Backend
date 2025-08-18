from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
import os

from config import full_path


class EmbeddingManager:

    def __init__(self, persist_directory=full_path):
        self.persist_directory = persist_directory
        self.vectordb = None
        # Creating an instance of OpenAIEmbeddings
        openai_key = os.getenv("OPENAI_API_KEY")
        self.embedding = OpenAIEmbeddings(openai_api_key=openai_key)

    # Method to create and persist embeddings
    def create_and_persist_embeddings(self, collection_name, chunks):
        """
        This method creates and persists the embeddings
        :param collection_name:  The name of the collection
        :param chunks:  The chunks to create and persist the embeddings
        :return:  None
        """
        # Creating an instance of Chroma with the sections and the embeddings
        self.vectordb = Chroma(embedding_function=self.embedding, persist_directory=self.persist_directory, collection_name=collection_name)

        for i in range(1000, len(chunks), 1000):
           arr = chunks[(i-1000):i]
           self.vectordb.add_documents(documents=arr)