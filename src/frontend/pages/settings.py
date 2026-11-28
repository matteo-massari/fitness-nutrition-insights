import time
import os
import uuid
from datetime import datetime

import streamlit as st

from frontend_utility import api as db
from frontend_utility import ui

# =========================
# Config pagina + stile
# =========================
st.set_page_config(page_title="Settings", layout="wide", initial_sidebar_state="collapsed")
ui.load_css()

# =========================
# Auth gate
# =========================
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Effettua il login per accedere.")
    st.stop()

user_id = st.session_state["user_id"]

# === Dati utente e aggiornamenti: tutto passa dal gateway ===
get_user_info = db.get_user_info


def _show(result):
    ok, msg = result
    st.success(msg) if ok else st.error(msg)


def update_username(user_id, new_username):
    _show(db.update_username(user_id, new_username))


def update_name(user_id, new_name):
    _show(db.update_name(user_id, new_name))


def update_surname(user_id, new_surname):
    _show(db.update_surname(user_id, new_surname))


def update_password(user_id, old_password, new_password):
    _show(db.update_password(user_id, old_password, new_password))

# =========================
# Layout colonne (convenzione di progetto)
# =========================
sidebar_col, main_col = st.columns([0.8, 6.2], gap="large")

with sidebar_col:
    # Mostriamo il nome attuale (se presente)
    _, _, current_name, current_surname = get_user_info(user_id)
    ui.render_sidebar(current_name, current_surname, user_id)

with main_col:
    # Header comune
    ui.render_header("Settings", "Gestisci profilo, password e dispositivo")

    st.subheader("Profilo Utente")
    username, email, name, surname = get_user_info(user_id)

    # === Sezioni separate ===
    col_a, col_b = st.columns(2)

    # --- Sezione: Cambia Username ---
    with col_a:
        with st.form("form_update_username", clear_on_submit=False):
            st.markdown("#### Cambia username")
            new_username = st.text_input("Nuovo username", value=username, key="username_input")
            submitted_user = st.form_submit_button("Aggiorna username")
            if submitted_user:
                if not new_username:
                    st.warning("L'username non può essere vuoto.")
                else:
                    update_username(user_id, new_username)
                    st.rerun()

    # --- Sezione: Cambia Password ---
    with col_b:
        with st.form("form_update_password", clear_on_submit=True):
            st.markdown("#### Cambia password")
            old_password = st.text_input("Vecchia password", type="password")
            new_password = st.text_input("Nuova password", type="password")
            submitted_pwd = st.form_submit_button("Aggiorna password")
            if submitted_pwd:
                if not old_password or not new_password:
                    st.warning("Compila sia la vecchia che la nuova password.")
                elif len(new_password) < 8:
                    st.warning("La nuova password deve avere almeno 8 caratteri.")
                else:
                    update_password(user_id, old_password, new_password)

    col_c, col_d = st.columns(2)

    # --- Sezione: Cambia Nome ---
    with col_c:
        with st.form("form_update_name", clear_on_submit=False):
            st.markdown("#### Cambia nome")
            new_name = st.text_input("Nuovo nome", value=name, key="name_input")
            submitted_name = st.form_submit_button("Aggiorna nome")
            if submitted_name:
                if not new_name:
                    st.warning("Il nome non può essere vuoto.")
                else:
                    update_name(user_id, new_name)
                    st.rerun()

    # --- Sezione: Cambia Cognome ---
    with col_d:
        with st.form("form_update_surname", clear_on_submit=False):
            st.markdown("#### Cambia cognome")
            new_surname = st.text_input("Nuovo cognome", value=surname, key="surname_input")
            submitted_surname = st.form_submit_button("Aggiorna cognome")
            if submitted_surname:
                if not new_surname:
                    st.warning("Il cognome non può essere vuoto.")
                else:
                    update_surname(user_id, new_surname)
                    st.rerun()

    # --- Dati non modificabili qui (email in sola lettura, se vuoi mantenerla visibile) ---
    with st.expander("Altre informazioni"):
        st.markdown(f"**Email (sola lettura):** {email}")

    # Logout
    st.divider()
    if st.button("Log out"):
        if "user_id" in st.session_state:
            del st.session_state["user_id"]
        st.success("Logout effettuato.")
        time.sleep(1)
        st.switch_page("app.py")
        st.rerun()

    st.divider()

    # --- Gestione dispositivi e sensori ---
    st.subheader("🔧 Gestione dispositivi e sensori")
    st.caption("Accedi alla pagina dove puoi rinominare, eliminare o aggiungere dispositivi e sensori.")

    col1, col2 = st.columns([1, 3])
    with col1:
        try:
            st.page_link("pages/manage_bindings.py", label="Vai alla gestione", icon="🔗")
        except Exception:
            if st.button("Apri gestione"):
                st.switch_page("pages/manage_bindings.py")
    with col2:
        st.caption("Puoi modificare i nomi dei dispositivi e dei sensori o rimuoverli definitivamente.")
