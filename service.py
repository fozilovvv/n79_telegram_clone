from session import Session
from utils import Response, generate_chat_id
from models.user import User
from datetime import datetime
from models.message import Message


from models.chat import Chat

session = Session()


def add_contact(new_contact_name : str):
    users = User.load()
    user = session.check_session()
    if user is None:
        return Response("You are not logged in",401)

    if new_contact_name not in users:
        return Response(f"This user({new_contact_name}) is not found your telegram db",401)

    if new_contact_name in users[user.username]["contacts"]:
        return Response(f"This user({new_contact_name}) is already added",401)

    if new_contact_name == user.username:
        return Response("You cannot add yourself",401)


    users[user.username]["contacts"].append(new_contact_name)
    User.save(users)
    return Response("Contact added✅✅",201)

def create_chat(reciever):
    users = User.load()
    user = session.check_session()
    if user is None:
        return Response("You are not logged in", 401)
    
    chats = Chat.load()

    chat_id = generate_chat_id(user.username, reciever)

    if chat_id in chats:
        return Response(f"This chat ({chat_id} already exists)", 401)
    if reciever not in users:
        return Response(f"This user ({reciever} is not found in your telegram db)", 401)
    if reciever == user.username:
        return Response("You can not create chat with yourself", 401)

    chat = Chat(chat_id)

    chat.users.append(user.username)
    chat.users.append(reciever)
    chats[chat_id] = chat.__dict__
    chat.save(chats)

    return Response(f"Chat({chat_id}) successfully created", 201)


# dzzzzzzzzzzzzzzzzzzzzzzzzz
def get_contacts():
    user = session.check_session()
    if not user:
        return Response("You are not logged in", 401)
    
    if not user.contacts:
        return Response("Your contact list is empty", 200)
    
    return Response("\n".join(user.contacts), 200)

def delete_contact(contact_name: str):
    users = User.load()
    user = session.check_session()
    
    if contact_name in user.contacts:
        user.contacts.remove(contact_name)
        users[user.username]['contacts'] = user.contacts
        User.save(users)
        return Response(f"Contact {contact_name} deleted", 200)
    
    return Response("Contact not found", 404)


# ----------------------------

def send_message(receiver_name: str, text: str):
    messages = Message.load()
    user = session.check_session()
    chats = Chat.load()
    
    chat_id = generate_chat_id(user.username, receiver_name)
    
    if chat_id not in chats:
        return Response("Chat not found. Create it first!", 404)

    new_msg = {
        "sender": user.username,
        "receiver": receiver_name,
        "message": text,
        "created_at": str(datetime.now())
    }
    messages.append(new_msg)
    Message.save(messages)

    chats[chat_id]['messages'].append(new_msg) # or new_msg.__dict__
    Chat.save(chats)
    return Response("Message sent ✅", 200)


def get_my_chats():
    user = session.check_session()
    if not user:
        return Response("Log in first", 401)

    all_chats = Chat.load()
    my_chat_list = []

    # Проходим по всем чатам в базе
    for chat_id, data in all_chats.items():
        # Если наш username есть в списке users этого чата
        if user.username in data['users']:
            # Находим имя собеседника
            companion = data['users'][0] if data['users'][1] == user.username else data['users'][1]
            my_chat_list.append(f"Chat with: {companion} (ID: {chat_id})")

    if not my_chat_list:
        return Response("No active chats found.", 200)
    
    return Response("\n".join(my_chat_list), 200)

def read_messages(chat_id: str):
    user = session.check_session()
    all_chats = Chat.load()

    if chat_id not in all_chats:
        return Response("Chat not found", 404)
    
    chat_data = all_chats[chat_id]
    
    if user.username not in chat_data['users']:
        return Response("Access denied!", 403)

    messages = chat_data['messages']
    if not messages:
        return Response("--- No messages yet ---", 200)

    history = []
    for msg in messages:
        sender = "You" if msg['sender'] == user.username else msg['sender']
        history.append(f"[{msg['created_at'][:16]}] {sender}: {msg['message']}")

    return Response("\n".join(history), 200)


