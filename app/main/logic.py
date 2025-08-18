from app.main.scraping.crawling_scraping import crawler_main
from app.main.scraping.prompt.prompt import Prompt
from lingua import Language, LanguageDetectorBuilder

languages = [Language.ENGLISH,Language.GERMAN]
detector = LanguageDetectorBuilder.from_languages(*languages).build()

def process_user_query(prompter_de, prompter_en ,user_input):
    """
    This function processes the user's query and generates a response
    :param prompter_de: the prompter for the German language
    :param prompter_en: the prompter for the English language
    :param user_input: the user's query
    :return:  a dictionary containing the response
    """
    language = detector.detect_language_of(user_input)
    if language != Language.ENGLISH and  language != Language.GERMAN:
        return {
            "content": "Please enter a message in English or German",
            "tool_calls": [],
            "response_metadata": {},
            "usage_metadata": {},
        }
    if language == Language.ENGLISH:
        response = prompter_en.query_to_response(user_input)

    else:
        response = prompter_de.query_to_response(user_input)

    return ai_message_to_dict(response)


def ai_message_to_dict(ai_message):
    return {
        "content": ai_message.content,
        "tool_calls": ai_message.tool_calls,
        "response_metadata": ai_message.response_metadata,
        "usage_metadata": ai_message.usage_metadata,
    }

def update_university_data():
    """
    This function updates information from the university website
    :return:  True if the information was updated successfully, False otherwise
    """
    crawler_main.main()
    return True