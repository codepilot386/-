from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserCreate(BaseModel):
    """
    회원가입 요청 스키마.
    """
    name: str = Field(min_length=1, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=255)


class UserResponse(BaseModel):
    """
    사용자 정보 응답 스키마.
    비밀번호는 절대 포함하지 않는다.
    """
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr


class UserInDB(BaseModel):
    """
    내부 로직(Repository/Service)에서 사용하는 DB 적재용 스키마.
    """
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    password: str