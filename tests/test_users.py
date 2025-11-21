import requests
import jsonschema
from schemas.user_schemas import *

BASE_URL = "https://reqres.in/api"
headers = {"X-API-Key": "reqres-free-v1"}

class TestUsersAPI:

    # Positive tests

    def test_get_users_200(self):
        response = requests.get(f"{BASE_URL}/users", headers=headers, verify=False)
        assert response.status_code == 200
        data = response.json()
        jsonschema.validate(data, USER_LIST_SCHEMA)

    def test_get_single_user_200(self):
        response = requests.get(f"{BASE_URL}/users/2", headers=headers, verify=False)
        assert response.status_code == 200
        data = response.json()
        jsonschema.validate(data["data"], USER_SCHEMA)

    def test_create_user_201(self):
        user_data = {
            "name": "Alex Alexov",
            "job": "QA Engineer"
        }
        response = requests.post(f"{BASE_URL}/users", json=user_data, headers=headers, verify=False)
        assert response.status_code == 201
        data = response.json()
        jsonschema.validate(data, CREATE_USER_SCHEMA)

    def test_update_user_put_200(self):
        update_data = {
            "name": "Alex Updated",
            "job": "Not QA Engineer"
        }
        response = requests.put(f"{BASE_URL}/users/5", json=update_data, headers=headers, verify=False)
        assert response.status_code == 200
        data = response.json()
        jsonschema.validate(data, UPDATE_USER_SCHEMA)

    def test_delete_user_204(self):
        response = requests.delete(f"{BASE_URL}/users/5", headers=headers, verify=False)
        assert response.status_code == 204
        assert response.text == ""

    # Negative tests

    def test_get_nonexistent_user_404(self):
        response = requests.get(f"{BASE_URL}/users/13", headers=headers, verify=False)
        assert response.status_code == 404
        assert response.text == "{}"

    def test_create_user_empty_name_400(self):
        invalid_data = {
            "name": "Alex",
        }
        response = requests.post(f"{BASE_URL}/register", json=invalid_data, headers=headers, verify=False)
        assert response.status_code == 400
        data = response.json()
        assert "error" in data

    def test_create_user_empty_data(self):
        empty_data = {
            "name": "",
            "job": ""
        }
        response = requests.post(f"{BASE_URL}/users", json=empty_data, verify=False)
        if response.status_code == 201:
            data = response.json()
            jsonschema.validate(data, CREATE_USER_SCHEMA)
