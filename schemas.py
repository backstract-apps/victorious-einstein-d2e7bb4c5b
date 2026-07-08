from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Goals(BaseModel):
    user_id: int
    target_date_dt: Any
    target_pomodoros: Optional[Union[int, float]]=None
    target_tasks: Optional[Union[int, float]]=None
    target_focus_minutes: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    actual_tasks: Optional[Union[int, float]]=None
    actual_focus_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadGoals(BaseModel):
    user_id: int
    target_date_dt: Any
    target_pomodoros: Optional[Union[int, float]]=None
    target_tasks: Optional[Union[int, float]]=None
    target_focus_minutes: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    actual_tasks: Optional[Union[int, float]]=None
    actual_focus_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Sessions(BaseModel):
    user_id: int
    task_id: Optional[Union[int, float]]=None
    session_type: str
    duration_minutes: int
    started_at_dt: Optional[Any]=None
    ended_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadSessions(BaseModel):
    user_id: int
    task_id: Optional[Union[int, float]]=None
    session_type: str
    duration_minutes: int
    started_at_dt: Optional[Any]=None
    ended_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: int
    tag_name: str
    created_at_dt: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: int
    tag_name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    priority: Optional[str]=None
    estimated_pomodoros: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    due_date_dt: Optional[Any]=None
    is_completed: Optional[Union[int, float]]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    priority: Optional[str]=None
    estimated_pomodoros: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    due_date_dt: Optional[Any]=None
    is_completed: Optional[Union[int, float]]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: int
    work_duration_minutes: Optional[Union[int, float]]=None
    short_break_duration_minutes: Optional[Union[int, float]]=None
    long_break_duration_minutes: Optional[Union[int, float]]=None
    daily_pomodoro_goal: Optional[Union[int, float]]=None
    notifications_enabled: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: int
    work_duration_minutes: Optional[Union[int, float]]=None
    short_break_duration_minutes: Optional[Union[int, float]]=None
    long_break_duration_minutes: Optional[Union[int, float]]=None
    daily_pomodoro_goal: Optional[Union[int, float]]=None
    notifications_enabled: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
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




class PostSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    task_id: Optional[Union[int, float]]=None
    session_type: str = Field(..., max_length=20)
    duration_minutes: Union[int, float] = Field(...)
    started_at_dt: Optional[str]=None
    ended_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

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



class PostUserSettings(BaseModel):
    user_id: Union[int, float] = Field(...)
    work_duration_minutes: Optional[Union[int, float]]=None
    short_break_duration_minutes: Optional[Union[int, float]]=None
    long_break_duration_minutes: Optional[Union[int, float]]=None
    daily_pomodoro_goal: Optional[Union[int, float]]=None
    notifications_enabled: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    work_duration_minutes: Optional[Union[int, float]]=None
    short_break_duration_minutes: Optional[Union[int, float]]=None
    long_break_duration_minutes: Optional[Union[int, float]]=None
    daily_pomodoro_goal: Optional[Union[int, float]]=None
    notifications_enabled: Optional[Union[int, float]]=None
    theme_preference: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Union[int, float] = Field(...)
    tag_name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: Optional[str]=None
    estimated_pomodoros: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    due_date_dt: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: Optional[str]=None
    estimated_pomodoros: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    due_date_dt: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    tag_name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGoals(BaseModel):
    user_id: Union[int, float] = Field(...)
    target_date_dt: str = Field(..., max_length=100)
    target_pomodoros: Optional[Union[int, float]]=None
    target_tasks: Optional[Union[int, float]]=None
    target_focus_minutes: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    actual_tasks: Optional[Union[int, float]]=None
    actual_focus_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    target_date_dt: str = Field(..., max_length=100)
    target_pomodoros: Optional[Union[int, float]]=None
    target_tasks: Optional[Union[int, float]]=None
    target_focus_minutes: Optional[Union[int, float]]=None
    actual_pomodoros: Optional[Union[int, float]]=None
    actual_tasks: Optional[Union[int, float]]=None
    actual_focus_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    task_id: Optional[Union[int, float]]=None
    session_type: str = Field(..., max_length=20)
    duration_minutes: Union[int, float] = Field(...)
    started_at_dt: Optional[str]=None
    ended_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetTaskTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
