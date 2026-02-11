import requests


def fetch_data_from_api(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raises HTTPError for bad status
        return response.json()

    except requests.exceptions.RequestException as e:
        print("Request error:", e)
    except ValueError as e:
        print("JSON decode error:", e)

    return None


def extract_user_info(api_response):
    if not api_response:
        return None

    data = api_response.get("data")  

    if not data:
        return None

    user_info = {
        "id": data.get("id"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "email": data.get("email"),
        "phone": data.get("phone"),
        "address": data.get("address"),
    }

    return user_info


def display_user_info(user_info):
    if user_info:
        print("\nUser Information:")
        for key, value in user_info.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
    else:
        print("No user information available.")


def save_to_file(user_info, filename="user_info.txt"):
    if user_info:
        try:
            with open(filename, "a", encoding="utf-8") as file:
                for key, value in user_info.items():
                    file.write(f"{key.replace('_', ' ').title()}: {value}\n")
            print(f"\nUser information saved to {filename}")
        except IOError as e:
            print("File write error:", e)


# ---------------- MAIN ---------------- #

url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"

api_response = fetch_data_from_api(url)
user_info = extract_user_info(api_response)
display_user_info(user_info)
save_to_file(user_info)
