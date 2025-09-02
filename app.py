import streamlit as st
from workflow import nodes
from workflow.state import PersonalDetails


EXECUTION_ORDER = [
    "ask_name", "ask_age", "ask_gender", "ask_email", 
    "ask_mobile", "ask_country", "ask_profession", "summary"
]


if "state" not in st.session_state:
    st.session_state.state: PersonalDetails = {
        "current_step": "ask_name",
        "name": None,
        "age": None,
        "gender": None,
        "email": None,
        "mobile": None,
        "country": None,
        "profession": None
    }
    st.session_state.current_index = 0
    st.session_state.messages = []


if not st.session_state.messages and st.session_state.current_index < len(EXECUTION_ORDER):
    current_step = EXECUTION_ORDER[st.session_state.current_index]
    question_fn = getattr(nodes, current_step)
    bot_msg = question_fn(st.session_state.state)
    st.session_state.messages.append(("bot", bot_msg))

st.title("Personal Details Bot")
st.write("This bot will collect your personal details step by step.")


for sender, msg in st.session_state.messages:
    if sender == "bot":
        st.chat_message("assistant").write(msg)
    else:
        st.chat_message("user").write(msg)


if st.session_state.current_index < len(EXECUTION_ORDER) - 1:  
    user_input = st.chat_input("Enter your response...")
    
    if user_input:
        st.session_state.messages.append(("user", user_input))

        current_step = EXECUTION_ORDER[st.session_state.current_index]
        process_fn_name = f"process_{current_step.split('_')[1]}"
        process_fn = getattr(nodes, process_fn_name)
        valid = process_fn(user_input, st.session_state.state)

        if valid:
            st.session_state.current_index += 1
            next_step = EXECUTION_ORDER[st.session_state.current_index]

            if next_step == "summary":
                summary = nodes.show_summary(st.session_state.state)
                st.session_state.messages.append(("bot", summary))
            else:
                question_fn = getattr(nodes, next_step)
                bot_msg = question_fn(st.session_state.state)
                st.session_state.messages.append(("bot", bot_msg))

            st.rerun()

        else:
            
            error_msg = "Invalid input, please try again."
            st.session_state.messages.append(("bot", error_msg))

            
            question_fn = getattr(nodes, current_step)
            bot_msg = question_fn(st.session_state.state)
            st.session_state.messages.append(("bot", bot_msg))

            st.rerun()

elif st.session_state.current_index == len(EXECUTION_ORDER) - 1:
    summary = nodes.show_summary(st.session_state.state)
    if not any(msg[1] == summary for msg in st.session_state.messages if msg[0] == "bot"):
        st.session_state.messages.append(("bot", summary))
        st.rerun()
    
    st.success("Conversation finished. All details collected!")
    details = {
        "Name": [st.session_state.state["name"]],
        "Age": [st.session_state.state["age"]],
        "Gender": [st.session_state.state["gender"]],
        "Email": [st.session_state.state["email"]],
        "Mobile": [st.session_state.state["mobile"]],
        "Country": [st.session_state.state["country"]],
        "Profession": [st.session_state.state["profession"]],
    }

    st.write("### Collected Information")
    st.table(details)

    
    if st.button("Start New Conversation"):
        st.session_state.state = {
            "current_step": "ask_name",
            "name": None,
            "age": None,
            "gender": None,
            "email": None,
            "mobile": None,
            "country": None,
            "profession": None
        }
        st.session_state.current_index = 0
        st.session_state.messages = []
        st.rerun()