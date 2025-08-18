from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
import os

from config import full_path

PROMPT_TEMPLATE = """
Answer the question based only on the following context. If a question is about the requirements for admission to a program, 
if you see "Entry restrictions do not apply" there are then no big requirements for admission to the program.
If you don't have enough information to answer the question, you can say that you don't have enough information about the question. please they
should visit the official website for more information.

{context}

---
Answer the question based on the above context: {query} 

"""


PROMPT_TEMPLATE_de = """
Beantworte die Frage nur basierend auf dem folgenden Kontext. 
Wenn eine Frage sich auf die Zulassungsvoraussetzungen für ein Programm bezieht und du 
siehst "keiner Zulassungsbeschränkung", dann gibt es keine großen Anforderungen für die Zulassung zu dem Programm. 
Wenn du nicht genügend Informationen hast, um die Frage zu beantworten, kannst du sagen, dass dir nicht genügend Informationen zur Frage vorliegen. 
Bitte besuchen Sie die offizielle Website für weitere Informationen.

{context}

---
Beantworten Sie die Frage basierend auf dem obigen Kontext: {query}
"""




class Prompt:

    def __init__(self, collection_name):
        """
        Initializes the Prompt class with the collection name.
        :param collection_name: The name of the collection to use for embeddings.
        """
        open_ai_api_key = os.getenv("OPENAI_API_KEY")
    # Prepare the DB
        self.embedding_function = OpenAIEmbeddings(openai_api_key=open_ai_api_key)
        self.model = ChatOpenAI( model = "gpt-3.5-turbo",openai_api_key=open_ai_api_key, temperature=0
                                 )
        if collection_name == 'german':
          self.PROMPT_TEMPLATE = PROMPT_TEMPLATE_de
          self.db = Chroma(persist_directory=full_path, embedding_function=self.embedding_function, collection_name="german_chunks")
        elif collection_name == 'english':
          self.PROMPT_TEMPLATE = PROMPT_TEMPLATE
          self.db = Chroma(persist_directory=full_path, embedding_function=self.embedding_function, collection_name="english_chunks")
        else :
          self.PROMPT_TEMPLATE = PROMPT_TEMPLATE
          self.db = Chroma(persist_directory=full_path, embedding_function=self.embedding_function, collection_name="chunks")




    def query_to_response(self, query):
        prompt = self.craft_prompt(query)
        response = self.get_response_from_model(prompt)
        return response

    def get_response_from_model(self, prompt):
         response_text = self.model.invoke(prompt)
         return response_text

    def get_results_from_db(self, query):
        results = self.db.similarity_search_with_relevance_scores(query, k=5)
        return results

    def set_prompt(self, query, db_results):
        context_text = "\n\n---\n\n".join([doc.page_content for doc, _score in db_results])
        prompt_template = ChatPromptTemplate.from_template(self.PROMPT_TEMPLATE)
        prompt = prompt_template.format(context=context_text, query=query)
        return prompt

    def craft_prompt(self,query):
        results = self.get_results_from_db(query)
        prompt = self.set_prompt(query, results)
        return prompt