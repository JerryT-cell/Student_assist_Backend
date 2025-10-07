from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import OpenAIEmbeddings
import os

from config import full_path

"""
This script is used to test the crawler and the prompt module
"""

PROMPT_TEMPLATE = """
Answer the question based only on the following context. If a question is about the requirements for admission to a program, 
if you see "Entry restrictions do not apply" there are then no big requirements for admission to the program.
If you don't have enough information to answer the question, you can say that you don't have enough information about the question. please they
should visit the official website for more information. Do not mention that a context is provided.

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


def getDB():
    openai_key = os.getenv("SECRET_KEY")
    embedding_function = OpenAIEmbeddings(openai_api_key=openai_key)
    db = Chroma(persist_directory=full_path, embedding_function=embedding_function, collection_name='chunks')
    return db


def top_k_results(query, db, k=5):
    results = db.similarity_search_with_relevance_scores(query, k=k)
    return results  # List of tuples (document, score)


def using_template(context_text, query):
    prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    prompt = prompt_template.format(context=context_text, query=query)
    return prompt



if __name__ == '__main__':
    db = getDB()
    query = "tell me about computer science at the university of saarland?"
    results = top_k_results(query, db)
    print(results)
    context_text = "\n\n---\n\n".join([doc.page_content for doc, _score in results])
    prompt = using_template(context_text, query)
    print(prompt)
