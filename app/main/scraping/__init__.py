from app.main.scraping.prompt.prompt import Prompt



def set_up_db_for_response(language):
    craft_prompt = Prompt(language)
    return craft_prompt