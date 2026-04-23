import TaskCard


def create_task_card(priority:int, text:str):
    new_card = TaskCard.card() 
    new_card.priority = priority
    new_card.text = text
    return new_card


def delete_task_card(task_card:list[TaskCard.card], card_num:int):
    i = 0 
    for i in len(task_card):
        card = task_card[i]
        if(card.id == card_num):
            card[i].remove
            return True


def view_task_card(task_card:list[TaskCard.card], card_num : int):
    for card in task_card:
        if(card.id == card_num):
            return card.text
        
       
def view_all_cards(cards:list[TaskCard.card] = TaskCard.card()):
    for card in cards:
        print("-----------------------------------")
        print("id: " + str(card.id))
        print("-----------------------------------")
        print("priority: " + str(card.priority) )
        print("-----------------------------------")
        print("task: " + str(card.text))
        print("-----------------------------------")