from models.message import Message
from models.user import User
import json
from json import JSONDecodeError

class Chat:
    def __init__(self,
                 chat_id
                 ):
        self.chat_id = chat_id
        self.users = list()
        self.messages = list()

    @staticmethod
    def load():
        try:
            with open('database/chats.json', 'r') as file:
                return json.load(file)
        except JSONDecodeError as e:
            return {}
        
    @staticmethod 
    def save(chats):
        with open('database/chats.json', 'w') as file:
            json.dump(chats, file,indent = 4)

    def __str__(self):
        return f"Chat => {self.chat_id}"
