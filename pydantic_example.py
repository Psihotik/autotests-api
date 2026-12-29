from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = Field(True, alias='isActive')

user = User(id=111, name='Alice', email='alice@exsmple.com')
user_data = {
    'id': 1,
    'name': 'Testman',
    'email': 'test@test.ru',
    'isActive': False
}
user_t = User(**user_data)
print(user_t.id, user.id)
