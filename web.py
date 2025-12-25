import streamlit as st
import functions

todos = functions.get_todos()


def add_todo():
    new_todo_text = st.session_state["new_todo"].strip()
    if new_todo_text == "":
        st.toast("El campo está vacío", icon="⚠️")
    else:
        todo = new_todo_text.capitalize() + "\n"
        todos.append(todo)
        functions.write_todos(todos)
        st.session_state["new_todo"] = ""
        st.toast("¡Tarea agregada!", icon="✅")


st.title("My Todo App")

for index, todo in enumerate(todos):
    check = st.checkbox(todo, key=todo)
    if check:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()  # volver a recargar la pagina


st.text_input(label="", placeholder="Add new todo...", on_change=add_todo,
              key="new_todo")

# st.session_state
