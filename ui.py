from services import login_user,register_user, logout_user
from utils import Response
from service import add_contact, create_chat, delete_contact, get_contacts, send_message, get_my_chats, read_messages


def menu():
    print("""
        Login          => 1
        Register       => 2
        Logout         => 3 
        Add contact    => 4
        Create Chat    => 5
        Get contacts   => 6
        Delete contact => 7
        Send message   => 8
        Get chat       => 9
        Exit        => q
    """)
    return input("...")



def run():
    while True:
        choice = menu()
        if choice == '1':
            username = input("Enter your username : ")
            password = input("Enter your password : ")
            response : Response = login_user(username,password)
            print(response)

        elif choice == '2':
            username = input("Enter your username : ")
            password = input("Enter your password : ")

            response: Response = register_user(username, password)
            print(response)

        elif choice == '3':
            response : Response = logout_user()
            print(response)

        elif choice == '4':
            new_contact_name = input("Enter new contact : ")
            response : Response = add_contact(new_contact_name)
            print(response)
        elif choice == 'q':
            break

        elif choice == '5':
            reciever = input("Enter your reciever : ")
            response = create_chat(reciever)
            print(response)


        elif choice == '6': 
            print(get_contacts())
            
        elif choice == '7': 
            name = input("Enter contact to delete: ")
            response = delete_contact(name)
            print(response)

        elif choice == '8':
            receiver = input("Who to? ")
            text = input("Your message: ")
            response = send_message(receiver, text)
            print(response)

        elif choice == '9': 
            res = get_my_chats()
            print("\n--- YOUR CHATS ---")
            print(res.message)
            
            if res.status_code == 200 and "active chats" not in res.message:
                find_chat = input("\nEnter Chat ID to read messages : ")
                if find_chat != 'q':
                    chat_res = read_messages(find_chat)
                    print("==============================")
                    print(chat_res.message)
                    print("==============================")

if __name__ == "__main__":
    run()