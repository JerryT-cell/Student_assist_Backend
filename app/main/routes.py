from flask import request, jsonify, Flask, Blueprint
from . import main
from .logic import process_user_query, update_university_data
from .scraping import set_up_db_for_response


#prompter_de = set_up_db_for_response('german')
#prompter_en = set_up_db_for_response('english')
prompter_simple = set_up_db_for_response('simple')
# Endpoint to handle chat messages
@main.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400
    # Process the user's message and generate a response

    response = process_user_query(prompter_simple,prompter_simple, user_input)
    return jsonify({'response': response})

# Endpoint to update information from the university website
@main.route('/update_info', methods=['POST'])
def update_info():
    # Code to fetch and update information from the website
    success = update_university_data()
    if success:
        return jsonify({'status': 'Information updated successfully'}), 200
    else:
        return jsonify({'error': 'Failed to update information'}), 500