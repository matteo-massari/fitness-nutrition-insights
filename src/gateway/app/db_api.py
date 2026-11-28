# Endpoint REST sopra CockroachDB: il frontend passa solo da qui, niente accesso diretto al DB.
# Ogni endpoint è un wrapper sottile di utility/database_connection.py.
from typing import Literal, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from utility import database_connection as db

router = APIRouter()

Domain = Literal["workout", "nutrition"]  # finisce nel nome tabella: whitelist obbligatoria


# ---------- Request bodies ----------
class RegisterIn(BaseModel):
    username: str = Field(..., min_length=1)
    email: str
    password: str = Field(..., min_length=1)

class LoginIn(BaseModel):
    login_input: str
    password: str
    method: Literal["Username", "Email"]

class ProfileIn(BaseModel):
    name: str
    surname: str
    gender: Optional[str] = None
    birthday: Optional[str] = None
    country: Optional[str] = None

class ValueIn(BaseModel):
    value: str = Field(..., min_length=1)

class HeightIn(BaseModel):
    height: float

class WeightIn(BaseModel):
    weight: float

class PasswordIn(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=8)

class DeviceIn(BaseModel):
    device_type_id: int
    device_type_name: str
    custom_device_name: Optional[str] = None

class SensorIn(BaseModel):
    sensor_type_id: int
    custom_name: Optional[str] = None

class FeedbackIn(BaseModel):
    recommendation_id: str
    is_positive: bool


# ---------- Utenti e autenticazione ----------
@router.post("/users")
def register_user(body: RegisterIn):
    return db.register_user(body.username, body.email, body.password)

@router.post("/auth/login")
def check_credentials(body: LoginIn):
    return db.check_credentials(body.login_input, body.password, body.method)

@router.get("/users/{user_id}/name")
def retrive_name(user_id: int):
    return db.retrive_name(user_id)

@router.get("/users/{user_id}/info")
def get_user_info(user_id: int):
    return db.get_user_info(user_id)

@router.post("/users/{user_id}/profile")
def complete_profile(user_id: int, body: ProfileIn):
    return db.complete_profile(user_id, body.name, body.surname, body.gender, body.birthday, body.country)

@router.put("/users/{user_id}/height")
def set_height(user_id: int, body: HeightIn):
    return db.set_height(user_id, body.height)

@router.post("/users/{user_id}/weight")
def set_weight(user_id: int, body: WeightIn):
    return db.set_weight(user_id, body.weight)

@router.put("/users/{user_id}/username")
def update_username(user_id: int, body: ValueIn):
    return db.update_username(user_id, body.value)

@router.put("/users/{user_id}/name")
def update_name(user_id: int, body: ValueIn):
    return db.update_name(user_id, body.value)

@router.put("/users/{user_id}/surname")
def update_surname(user_id: int, body: ValueIn):
    return db.update_surname(user_id, body.value)

@router.put("/users/{user_id}/password")
def update_password(user_id: int, body: PasswordIn):
    return db.update_password(user_id, body.old_password, body.new_password)


# ---------- Cataloghi ----------
@router.get("/catalog/device-types")
def get_device_types():
    return db.get_device_types()

@router.get("/catalog/device-types/{device_type_id}/sensors")
def get_sensors_for_device_type(device_type_id: int):
    return db.get_sensors_for_device_type(device_type_id)

@router.get("/catalog/sensor-types")
def list_all_sensor_types():
    return db.list_all_sensor_types()

@router.get("/catalog/activities")
def activity_default():
    return db.activity_default()

@router.get("/catalog/foods")
def default_food():
    return db.default_food()

@router.get("/catalog/foods/by-name")
def get_food_by_name(name: str):
    return db.get_food_by_name(name)


# ---------- Dispositivi ----------
@router.get("/users/{user_id}/devices")
def list_user_devices_detailed(user_id: int):
    return db.list_user_devices_detailed(user_id)

@router.post("/users/{user_id}/devices")
def bind_device(user_id: int, body: DeviceIn):
    return db.bind_device(user_id, body.device_type_id, body.device_type_name, body.custom_device_name)

@router.patch("/users/{user_id}/devices/{device_id}")
def rename_device(user_id: int, device_id: int, body: ValueIn):
    return db.rename_device(device_id, user_id, body.value)

@router.delete("/users/{user_id}/devices/{device_id}")
def delete_device(user_id: int, device_id: int):
    return db.delete_device(device_id, user_id)


# ---------- Sensori ----------
@router.get("/users/{user_id}/sensors")
def list_user_bound_sensors_full(user_id: int):
    return db.list_user_bound_sensors_full(user_id)

@router.post("/users/{user_id}/sensors")
def bind_single_sensor(user_id: int, body: SensorIn):
    return db.bind_single_sensor(user_id, body.sensor_type_id, body.custom_name)

@router.patch("/users/{user_id}/sensors/{sensor_id}")
def rename_user_sensor(user_id: int, sensor_id: int, body: ValueIn):
    return db.rename_user_sensor(sensor_id, user_id, body.value)

@router.delete("/users/{user_id}/sensors/{sensor_id}")
def delete_user_sensor(user_id: int, sensor_id: int):
    return db.delete_user_sensor(sensor_id, user_id)

@router.post("/users/{user_id}/sensors/{sensor_id}/toggle")
def toggle_sensor_status(user_id: int, sensor_id: int):
    return db.toggle_sensor_status(sensor_id, user_id)


# ---------- Cibi personalizzati ----------
@router.get("/users/{user_id}/foods")
def personalized_food(user_id: int):
    return db.personalized_food(user_id)

@router.get("/users/{user_id}/foods/by-name")
def get_personalized_food_by_name(user_id: int, name: str):
    return db.get_personalized_food_by_name(user_id, name)

@router.post("/users/{user_id}/foods")
def insert_personalized_food(user_id: int, food: dict):
    return db.insert_personalized_food(user_id, food)

@router.delete("/users/{user_id}/foods/{user_food_id}")
def delete_personalized_food(user_id: int, user_food_id: int):
    return db.delete_personalized_food(user_food_id, user_id)


# ---------- Raccomandazioni ----------
@router.get("/users/{user_id}/recommendations/{domain}")
def get_recommendations(user_id: int, domain: Domain):
    return db._get_recommendations(user_id, domain)

@router.post("/users/{user_id}/recommendations/{domain}/feedback")
def log_feedback(user_id: int, domain: Domain, body: FeedbackIn):
    db._log_feedback(user_id, body.recommendation_id, domain, body.is_positive)
    return True

@router.post("/users/{user_id}/recommendations/{domain}/reset")
def reset_preferences(user_id: int, domain: Domain):
    return db._reset_user_history(user_id, domain)
