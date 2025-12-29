from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Articles(BaseModel):
    title: Optional[str]=None
    slug: Optional[str]=None
    category_id: Optional[int]=None
    author_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadArticles(BaseModel):
    title: Optional[str]=None
    slug: Optional[str]=None
    category_id: Optional[int]=None
    author_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    article_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    article_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostArticles(BaseModel):
    title: Optional[str]=None
    slug: Optional[str]=None
    category_id: Optional[int]=None
    author_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    article_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    article_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutArticlesId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    slug: Optional[str]=None
    category_id: Optional[int]=None
    author_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetArticlesIdQueryParams(BaseModel):
    """Query parameter validation for get_articles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteArticlesIdQueryParams(BaseModel):
    """Query parameter validation for delete_articles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
