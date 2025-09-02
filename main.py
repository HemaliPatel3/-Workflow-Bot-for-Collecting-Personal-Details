from workflow.graph import build_graph
from workflow import nodes
from workflow.state import PersonalDetails

def run_bot():
    state: PersonalDetails = {
        "current_step": "ask_name",
        "name": None,
        "age": None,
        "gender": None,
        "email": None,
        "mobile": None,
        "country": None,
        "profession": None
    }
    
    app = build_graph() 

    execution_order = [
        "ask_name", "ask_age", "ask_gender", "ask_email", 
        "ask_mobile", "ask_country", "ask_profession", "summary"
    ]
    
    current_index = 0
    
    while current_index < len(execution_order) - 1:  
        current_step = execution_order[current_index]
        
        
        question_fn = getattr(nodes, current_step)
        print("Bot:", question_fn(state))
        
        user_input = input("You: ")
        
        
        process_fn_name = f"process_{current_step.split('_')[1]}"
        process_fn = getattr(nodes, process_fn_name, None)
        
        if process_fn and process_fn(user_input, state):
            
            current_index += 1
        else:
            print("Invalid input, please try again.\n")
    
    print("\nBot:", nodes.show_summary(state))

if __name__ == "__main__":
    run_bot()