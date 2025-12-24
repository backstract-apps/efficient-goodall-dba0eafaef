from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SearchHistory(BaseModel):
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSearchHistory(BaseModel):
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserPreferences(BaseModel):
    user_id: Optional[int]=None
    default_language: Optional[str]=None
    default_region: Optional[str]=None
    safe_search_enabled: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUserPreferences(BaseModel):
    user_id: Optional[int]=None
    default_language: Optional[str]=None
    default_region: Optional[str]=None
    safe_search_enabled: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SavedSearches(BaseModel):
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_filters: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSavedSearches(BaseModel):
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_filters: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUserPreferencesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    default_language: Optional[str]=None
    default_region: Optional[str]=None
    safe_search_enabled: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSavedSearches(BaseModel):
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_filters: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSearchHistoryId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserPreferences(BaseModel):
    user_id: Optional[int]=None
    default_language: Optional[str]=None
    default_region: Optional[str]=None
    safe_search_enabled: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavedSearchesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_filters: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSearchHistory(BaseModel):
    user_id: Optional[int]=None
    query_text: Optional[str]=None
    search_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSearchHistoryIdQueryParams(BaseModel):
    """Query parameter validation for get_search_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSavedSearchesIdQueryParams(BaseModel):
    """Query parameter validation for get_saved_searches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavedSearchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_saved_searches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSearchHistoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_search_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
