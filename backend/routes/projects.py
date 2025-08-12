from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

from ..models import Project, ProjectCreate, ProjectUpdate, APIResponse
from ..database import projects_repo

router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("/", response_model=List[Project])
async def get_projects(
    category: Optional[str] = Query(None, description="Filter by category"),
    featured: Optional[bool] = Query(None, description="Filter by featured status"),
    limit: int = Query(50, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get all projects with optional filtering"""
    try:
        filter_dict = {}
        if category:
            filter_dict["category"] = category
        if featured is not None:
            filter_dict["featured"] = featured
        
        projects = await projects_repo.get_all(filter_dict, skip=skip, limit=limit)
        
        # Convert ObjectId to string for response
        for project in projects:
            project["id"] = str(project["_id"])
            del project["_id"]
        
        return projects
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching projects: {str(e)}")

@router.get("/{project_id}", response_model=Project)
async def get_project(project_id: str):
    """Get specific project by ID"""
    try:
        project = await projects_repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        project["id"] = str(project["_id"])
        del project["_id"]
        return project
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching project: {str(e)}")

@router.post("/", response_model=APIResponse)
async def create_project(project: ProjectCreate):
    """Create new project"""
    try:
        project_dict = project.dict()
        project_dict["created_at"] = datetime.utcnow()
        project_dict["updated_at"] = datetime.utcnow()
        
        project_id = await projects_repo.create(project_dict)
        
        return APIResponse(
            success=True,
            message="Project created successfully",
            data={"id": project_id}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating project: {str(e)}")

@router.put("/{project_id}", response_model=APIResponse)
async def update_project(project_id: str, project_update: ProjectUpdate):
    """Update existing project"""
    try:
        # Check if project exists
        existing_project = await projects_repo.get_by_id(project_id)
        if not existing_project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        # Prepare update data
        update_dict = {k: v for k, v in project_update.dict().items() if v is not None}
        if update_dict:
            update_dict["updated_at"] = datetime.utcnow()
            
            success = await projects_repo.update(project_id, update_dict)
            if success:
                return APIResponse(
                    success=True,
                    message="Project updated successfully"
                )
            else:
                raise HTTPException(status_code=500, detail="Failed to update project")
        
        return APIResponse(
            success=True,
            message="No changes to update"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating project: {str(e)}")

@router.delete("/{project_id}", response_model=APIResponse)
async def delete_project(project_id: str):
    """Delete project"""
    try:
        # Check if project exists
        existing_project = await projects_repo.get_by_id(project_id)
        if not existing_project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        success = await projects_repo.delete(project_id)
        if success:
            return APIResponse(
                success=True,
                message="Project deleted successfully"
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to delete project")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting project: {str(e)}")

@router.get("/categories/list")
async def get_categories():
    """Get list of all categories with counts"""
    try:
        # Get distinct categories
        pipeline = [
            {"$group": {"_id": "$category", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        
        categories = []
        async for doc in projects_repo.collection.aggregate(pipeline):
            categories.append({
                "id": doc["_id"],
                "name": doc["_id"].title(),
                "count": doc["count"]
            })
        
        # Add "all" category
        total_count = await projects_repo.count()
        all_category = {
            "id": "all",
            "name": "Todos",
            "count": total_count
        }
        
        return [all_category] + categories
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching categories: {str(e)}")