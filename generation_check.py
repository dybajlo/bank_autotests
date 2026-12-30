from models import CreateUserRequest
from creation_rules import generate_model


user = generate_model(CreateUserRequest)

print(user)