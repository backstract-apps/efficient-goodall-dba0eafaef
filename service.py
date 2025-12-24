from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_user_preferences_id(db: Session, id: int):

    query = db.query(models.UserPreferences)
    query = query.filter(and_(models.UserPreferences.id == id))

    user_preferences_one = query.first()

    user_preferences_one = (
        (
            user_preferences_one.to_dict()
            if hasattr(user_preferences_one, "to_dict")
            else vars(user_preferences_one)
        )
        if user_preferences_one
        else user_preferences_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_one": user_preferences_one},
    }
    return res


async def get_search_history(db: Session):

    query = db.query(models.SearchHistory)

    search_history_all = query.all()
    search_history_all = (
        [new_data.to_dict() for new_data in search_history_all]
        if search_history_all
        else search_history_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"search_history_all": search_history_all},
    }
    return res


async def get_search_history_id(db: Session, id: int):

    query = db.query(models.SearchHistory)
    query = query.filter(and_(models.SearchHistory.id == id))

    search_history_one = query.first()

    search_history_one = (
        (
            search_history_one.to_dict()
            if hasattr(search_history_one, "to_dict")
            else vars(search_history_one)
        )
        if search_history_one
        else search_history_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"search_history_one": search_history_one},
    }
    return res


async def get_user_preferences(db: Session):

    query = db.query(models.UserPreferences)

    user_preferences_all = query.all()
    user_preferences_all = (
        [new_data.to_dict() for new_data in user_preferences_all]
        if user_preferences_all
        else user_preferences_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_all": user_preferences_all},
    }
    return res


async def get_saved_searches_id(db: Session, id: int):

    query = db.query(models.SavedSearches)
    query = query.filter(and_(models.SavedSearches.id == id))

    saved_searches_one = query.first()

    saved_searches_one = (
        (
            saved_searches_one.to_dict()
            if hasattr(saved_searches_one, "to_dict")
            else vars(saved_searches_one)
        )
        if saved_searches_one
        else saved_searches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_searches_one": saved_searches_one},
    }
    return res


async def put_user_preferences_id(db: Session, raw_data: schemas.PutUserPreferencesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    default_language: str = raw_data.default_language
    default_region: str = raw_data.default_region
    safe_search_enabled: int = raw_data.safe_search_enabled
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserPreferences)
    query = query.filter(and_(models.UserPreferences.id == id))
    user_preferences_edited_record = query.first()

    if user_preferences_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "default_region": default_region,
            "default_language": default_language,
            "safe_search_enabled": safe_search_enabled,
        }.items():
            setattr(user_preferences_edited_record, key, value)

        db.commit()

        # db.refresh(user_preferences_edited_record)

        user_preferences_edited_record = (
            user_preferences_edited_record.to_dict()
            if hasattr(user_preferences_edited_record, "to_dict")
            else vars(user_preferences_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_edited_record": user_preferences_edited_record},
    }
    return res


async def delete_user_preferences_id(db: Session, id: int):

    query = db.query(models.UserPreferences)
    query = query.filter(and_(models.UserPreferences.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_preferences_deleted = record_to_delete.to_dict()
    else:
        user_preferences_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_deleted": user_preferences_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_verified": is_verified,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_saved_searches(db: Session):

    query = db.query(models.SavedSearches)

    saved_searches_all = query.all()
    saved_searches_all = (
        [new_data.to_dict() for new_data in saved_searches_all]
        if saved_searches_all
        else saved_searches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_searches_all": saved_searches_all},
    }
    return res


async def post_saved_searches(db: Session, raw_data: schemas.PostSavedSearches):
    user_id: int = raw_data.user_id
    query_text: str = raw_data.query_text
    search_filters: str = raw_data.search_filters
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "query_text": query_text,
        "created_at_dt": created_at_dt,
        "search_filters": search_filters,
    }
    new_saved_searches = models.SavedSearches(**record_to_be_added)
    db.add(new_saved_searches)
    db.commit()
    # db.refresh(new_saved_searches)
    saved_searches_inserted_record = new_saved_searches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_searches_inserted_record": saved_searches_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_search_history_id(db: Session, raw_data: schemas.PutSearchHistoryId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    query_text: str = raw_data.query_text
    search_type: str = raw_data.search_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SearchHistory)
    query = query.filter(and_(models.SearchHistory.id == id))
    search_history_edited_record = query.first()

    if search_history_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "query_text": query_text,
            "search_type": search_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(search_history_edited_record, key, value)

        db.commit()

        # db.refresh(search_history_edited_record)

        search_history_edited_record = (
            search_history_edited_record.to_dict()
            if hasattr(search_history_edited_record, "to_dict")
            else vars(search_history_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"search_history_edited_record": search_history_edited_record},
    }
    return res


async def delete_saved_searches_id(db: Session, id: int):

    query = db.query(models.SavedSearches)
    query = query.filter(and_(models.SavedSearches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        saved_searches_deleted = record_to_delete.to_dict()
    else:
        saved_searches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_searches_deleted": saved_searches_deleted},
    }
    return res


async def delete_search_history_id(db: Session, id: int):

    query = db.query(models.SearchHistory)
    query = query.filter(and_(models.SearchHistory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        search_history_deleted = record_to_delete.to_dict()
    else:
        search_history_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"search_history_deleted": search_history_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_user_preferences(db: Session, raw_data: schemas.PostUserPreferences):
    user_id: int = raw_data.user_id
    default_language: str = raw_data.default_language
    default_region: str = raw_data.default_region
    safe_search_enabled: int = raw_data.safe_search_enabled
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "default_region": default_region,
        "default_language": default_language,
        "safe_search_enabled": safe_search_enabled,
    }
    new_user_preferences = models.UserPreferences(**record_to_be_added)
    db.add(new_user_preferences)
    db.commit()
    # db.refresh(new_user_preferences)
    user_preferences_inserted_record = new_user_preferences.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_preferences_inserted_record": user_preferences_inserted_record},
    }
    return res


async def put_saved_searches_id(db: Session, raw_data: schemas.PutSavedSearchesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    query_text: str = raw_data.query_text
    search_filters: str = raw_data.search_filters
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SavedSearches)
    query = query.filter(and_(models.SavedSearches.id == id))
    saved_searches_edited_record = query.first()

    if saved_searches_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "query_text": query_text,
            "created_at_dt": created_at_dt,
            "search_filters": search_filters,
        }.items():
            setattr(saved_searches_edited_record, key, value)

        db.commit()

        # db.refresh(saved_searches_edited_record)

        saved_searches_edited_record = (
            saved_searches_edited_record.to_dict()
            if hasattr(saved_searches_edited_record, "to_dict")
            else vars(saved_searches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_searches_edited_record": saved_searches_edited_record},
    }
    return res


async def post_search_history(db: Session, raw_data: schemas.PostSearchHistory):
    user_id: int = raw_data.user_id
    query_text: str = raw_data.query_text
    search_type: str = raw_data.search_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "query_text": query_text,
        "search_type": search_type,
        "created_at_dt": created_at_dt,
    }
    new_search_history = models.SearchHistory(**record_to_be_added)
    db.add(new_search_history)
    db.commit()
    # db.refresh(new_search_history)
    search_history_inserted_record = new_search_history.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"search_history_inserted_record": search_history_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_verified": is_verified,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
