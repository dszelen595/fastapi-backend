def users_schema(user) -> dict:
    return {"id": str(user["_id"]), #este objeto lo transformo en string
            "username": user["username"],
            "email": user["email"]
            }  

def users_list_schema(users) -> list:
    return [users_schema(user) for user in users]


