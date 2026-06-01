from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Categories(BaseModel):
    name: str
    slug: str
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    slug: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaderboardEntries(BaseModel):
    user_id: int
    period: str
    rank: int
    score_snapshot: float
    calculated_at_dt: Optional[Any]=None


class ReadLeaderboardEntries(BaseModel):
    user_id: int
    period: str
    rank: int
    score_snapshot: float
    calculated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: int
    type: str
    message: str
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    type: str
    message: str
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    username: str
    photo_url: Optional[str]=None
    bio: Optional[str]=None
    elo_score: Optional[float]=None
    rank_position: Optional[Union[int, float]]=None
    is_votable: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    username: str
    photo_url: Optional[str]=None
    bio: Optional[str]=None
    elo_score: Optional[float]=None
    rank_position: Optional[Union[int, float]]=None
    is_votable: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reports(BaseModel):
    reporter_id: int
    reported_user_id: int
    reason: str
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReports(BaseModel):
    reporter_id: int
    reported_user_id: int
    reason: str
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserRoles(BaseModel):
    user_id: int
    role: str
    created_at_dt: Optional[Any]=None


class ReadUserRoles(BaseModel):
    user_id: int
    role: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Votes(BaseModel):
    voter_id: int
    subject_id: int
    vote_type: str
    score_delta: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadVotes(BaseModel):
    voter_id: int
    subject_id: int
    vote_type: str
    score_delta: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    photo_url: Optional[str]=None
    bio: Optional[str]=None
    elo_score: Optional[Any]=None
    rank_position: Optional[int]=None
    is_votable: Optional[int]=None
    category_id: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    photo_url: Optional[str]=None
    bio: Optional[str]=None
    elo_score: Optional[Any]=None
    rank_position: Optional[int]=None
    is_votable: Optional[int]=None
    category_id: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: int = Field(...)
    type: str = Field(..., max_length=50)
    message: str = Field(..., max_length=100)
    is_read: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    type: str = Field(..., max_length=50)
    message: str = Field(..., max_length=100)
    is_read: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReports(BaseModel):
    reporter_id: int = Field(...)
    reported_user_id: int = Field(...)
    reason: str = Field(..., max_length=255)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportsId(BaseModel):
    id: str = Field(..., max_length=100)
    reporter_id: Union[int, float] = Field(...)
    reported_user_id: Union[int, float] = Field(...)
    reason: str = Field(..., max_length=255)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVotes(BaseModel):
    voter_id: Union[int, float] = Field(...)
    subject_id: Union[int, float] = Field(...)
    vote_type: str = Field(..., max_length=10)
    score_delta: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVotesId(BaseModel):
    id: str = Field(..., max_length=100)
    voter_id: Union[int, float] = Field(...)
    subject_id: Union[int, float] = Field(...)
    vote_type: str = Field(..., max_length=10)
    score_delta: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRoles(BaseModel):
    user_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserRolesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboardEntries(BaseModel):
    user_id: Union[int, float] = Field(...)
    period: str = Field(..., max_length=20)
    rank: Union[int, float] = Field(...)
    score_snapshot: Any = Field(...)
    calculated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    period: str = Field(..., max_length=20)
    rank: Union[int, float] = Field(...)
    score_snapshot: Any = Field(...)
    calculated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVotesIdQueryParams(BaseModel):
    """Query parameter validation for get_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserRolesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserRolesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboard_entries_id"""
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
