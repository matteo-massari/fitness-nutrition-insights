# Client HTTP verso il gateway: stessi nomi e stessi valori di ritorno del vecchio
# utility/database_connection.py, così le pagine cambiano solo l'import.
# Le tuple arrivano come liste JSON (l'unpacking funziona uguale) e le date come stringhe ISO.
import os

import requests

GATEWAY_URL = os.getenv("GATEWAY_URL", "http://gateway:8000").rstrip("/")


def _call(method: str, path: str, **kwargs):
    r = requests.request(method, f"{GATEWAY_URL}{path}", timeout=15, **kwargs)
    r.raise_for_status()
    return r.json()


# ---------- Utenti e autenticazione ----------
def register_user(username, email, password):
    return _call("POST", "/users", json={"username": username, "email": email, "password": password})

def check_credentials(login_input, password, method):
    try:
        return _call("POST", "/auth/login",
                     json={"login_input": login_input, "password": password, "method": method})
    except requests.RequestException:
        return "error", None

def retrive_name(user_id):
    return _call("GET", f"/users/{user_id}/name")

def get_user_info(user_id):
    return _call("GET", f"/users/{user_id}/info")

def complete_profile(user_id, name, surname, gender, birthday, country):
    return _call("POST", f"/users/{user_id}/profile", json={
        "name": name, "surname": surname, "gender": gender,
        "birthday": str(birthday) if birthday else None, "country": country,
    })

def set_height(user_id, height):
    return _call("PUT", f"/users/{user_id}/height", json={"height": height})

def set_weight(user_id, weight):
    return _call("POST", f"/users/{user_id}/weight", json={"weight": weight})

def update_username(user_id, new_username):
    return _call("PUT", f"/users/{user_id}/username", json={"value": new_username})

def update_name(user_id, new_name):
    return _call("PUT", f"/users/{user_id}/name", json={"value": new_name})

def update_surname(user_id, new_surname):
    return _call("PUT", f"/users/{user_id}/surname", json={"value": new_surname})

def update_password(user_id, old_password, new_password):
    return _call("PUT", f"/users/{user_id}/password",
                 json={"old_password": old_password, "new_password": new_password})


# ---------- Cataloghi ----------
def get_device_types():
    return _call("GET", "/catalog/device-types")

def get_sensors_for_device_type(device_type_id):
    return _call("GET", f"/catalog/device-types/{device_type_id}/sensors")

def list_all_sensor_types():
    return _call("GET", "/catalog/sensor-types")

def activity_default():
    return _call("GET", "/catalog/activities")

def default_food():
    return _call("GET", "/catalog/foods")

def get_food_by_name(food_name):
    return _call("GET", "/catalog/foods/by-name", params={"name": food_name})


# ---------- Dispositivi ----------
def list_user_devices_detailed(user_id):
    return _call("GET", f"/users/{user_id}/devices")

def bind_device(user_id, device_type_id, device_type_name, custom_device_name=None):
    return _call("POST", f"/users/{user_id}/devices", json={
        "device_type_id": device_type_id, "device_type_name": device_type_name,
        "custom_device_name": custom_device_name,
    })

def rename_device(device_id, user_id, new_name):
    return _call("PATCH", f"/users/{user_id}/devices/{device_id}", json={"value": new_name})

def delete_device(device_id, user_id):
    return _call("DELETE", f"/users/{user_id}/devices/{device_id}")


# ---------- Sensori ----------
def list_user_bound_sensors_full(user_id):
    return _call("GET", f"/users/{user_id}/sensors")

def bind_single_sensor(user_id, sensor_type_id, custom_name=None):
    return _call("POST", f"/users/{user_id}/sensors",
                 json={"sensor_type_id": sensor_type_id, "custom_name": custom_name})

def rename_user_sensor(sensor_id, user_id, new_name):
    return _call("PATCH", f"/users/{user_id}/sensors/{sensor_id}", json={"value": new_name})

def delete_user_sensor(sensor_id, user_id):
    return _call("DELETE", f"/users/{user_id}/sensors/{sensor_id}")

def toggle_sensor_status(sensor_id, user_id):
    return _call("POST", f"/users/{user_id}/sensors/{sensor_id}/toggle")


# ---------- Cibi personalizzati ----------
def personalized_food(user_id):
    return _call("GET", f"/users/{user_id}/foods")

def get_personalized_food_by_name(user_id, food_name):
    return _call("GET", f"/users/{user_id}/foods/by-name", params={"name": food_name})

def insert_personalized_food(user_id, food):
    return _call("POST", f"/users/{user_id}/foods", json=food)

def delete_personalized_food(user_food_id, user_id):
    return _call("DELETE", f"/users/{user_id}/foods/{user_food_id}")


# ---------- Raccomandazioni ----------
def get_available_recommendations(user_id):
    return _call("GET", f"/users/{user_id}/recommendations/workout")

def get_available_nutrition_recommendations(user_id):
    return _call("GET", f"/users/{user_id}/recommendations/nutrition")

def _feedback(user_id, recommendation_id, domain, is_positive):
    _call("POST", f"/users/{user_id}/recommendations/{domain}/feedback",
          json={"recommendation_id": str(recommendation_id), "is_positive": is_positive})

def log_positive_feedback(user_id, recommendation_id):
    _feedback(user_id, recommendation_id, "workout", True)

def log_negative_feedback(user_id, recommendation_id):
    _feedback(user_id, recommendation_id, "workout", False)

def log_positive_nutrition_feedback(user_id, recommendation_id):
    _feedback(user_id, recommendation_id, "nutrition", True)

def log_negative_nutrition_feedback(user_id, recommendation_id):
    _feedback(user_id, recommendation_id, "nutrition", False)

def reset_user_workout_preferences(user_id):
    return _call("POST", f"/users/{user_id}/recommendations/workout/reset")

def reset_user_nutrition_preferences(user_id):
    return _call("POST", f"/users/{user_id}/recommendations/nutrition/reset")
