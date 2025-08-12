from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId
import uuid

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate
    
    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)
    
    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema, handler):
        return {"type": "string"}

# Project Models (Portfolio)
class ProjectBase(BaseModel):
    title: str
    category: str
    description: str
    image: str
    client: str
    year: str
    tags: List[str] = []
    featured: bool = False

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    client: Optional[str] = None
    year: Optional[str] = None
    tags: Optional[List[str]] = None
    featured: Optional[bool] = None

class Project(ProjectBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

# Template Models (Products)
class TemplateBase(BaseModel):
    title: str
    category: str
    description: str
    image: str
    price: float
    format: str
    features: List[str] = []
    download_link: Optional[str] = None
    active: bool = True

class TemplateCreate(TemplateBase):
    pass

class TemplateUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    price: Optional[float] = None
    format: Optional[str] = None
    features: Optional[List[str]] = None
    download_link: Optional[str] = None
    active: Optional[bool] = None

class Template(TemplateBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    sales: int = 0
    rating: float = 4.9
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

# Contact Models
class ContactCreate(BaseModel):
    name: str
    email: EmailStr
    band: Optional[str] = None
    project: Optional[str] = None
    message: str

class Contact(ContactCreate):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    status: str = "pending"  # pending, replied, closed
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

# Order Models
class OrderItem(BaseModel):
    template_id: PyObjectId
    title: str
    price: float

class OrderCreate(BaseModel):
    customer_email: EmailStr
    customer_name: str
    items: List[OrderItem]
    payment_method: str = "pix"

class Order(OrderCreate):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    total: float
    status: str = "pending"  # pending, paid, delivered
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

# Admin/Settings Models
class AboutInfo(BaseModel):
    name: str
    title: str
    description: str
    skills: List[str]
    image: str
    experience: str

class ContactInfo(BaseModel):
    email: str
    phone: str
    location: str
    social: Dict[str, str]

class SiteStats(BaseModel):
    projects_completed: int
    years_experience: int
    bands_served: int
    templates_created: int

class AdminSettings(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    about: AboutInfo
    contact: ContactInfo
    stats: SiteStats
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class AdminSettingsUpdate(BaseModel):
    about: Optional[AboutInfo] = None
    contact: Optional[ContactInfo] = None
    stats: Optional[SiteStats] = None

# Response Models
class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None

class PaginatedResponse(BaseModel):
    success: bool
    message: str
    data: List[Any]
    total: int
    page: int
    limit: int
    total_pages: int