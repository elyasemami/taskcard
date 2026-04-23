from TaskCardManager import create_task_card, view_all_cards
import TaskCard
def main():
    
    card_list:list = []
    
    name = input("what's your name?  ")
    print("Hi " + name)    

    print("type a priority number: ")
    priority = int(input())
    print("write what needs to be done:  ")
    
    text = input()
    
    card = create_task_card(priority, text)
    card_list.append(card)

    view_all_cards(card_list)



if __name__ == "__main__":
    main()
