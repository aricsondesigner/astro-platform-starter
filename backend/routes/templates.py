from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime

from ..models import Template, TemplateCreate, TemplateUpdate, APIResponse
from ..database import templates_repo

router = APIRouter(prefix="/templates", tags=["templates"])

@router.get("/", response_model=List[Template])
async def get_templates(
    category: Optional[str] = Query(None, description="Filter by category"),
    active: Optional[bool] = Query(True, description="Filter by active status"),
    limit: int = Query(50, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get all templates with optional filtering"""
    try:
        filter_dict = {}
        if category:
            filter_dict["category"] = category
        if active is not None:
            filter_dict["active"] = active
        
        templates = await templates_repo.get_all(filter_dict, skip=skip, limit=limit)
        
        # Convert ObjectId to string for response
        for template in templates:
            template["id"] = str(template["_id"])
            del template["_id"]
        
        return templates
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching templates: {str(e)}")

@router.get("/{template_id}", response_model=Template)
async def get_template(template_id: str):
    """Get specific template by ID"""
    try:
        template = await templates_repo.get_by_id(template_id)
        if not template:
            raise HTTPException(status_code=404, detail="Template not found")
        
        template["id"] = str(template["_id"])
        del template["_id"]
        return template
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching template: {str(e)}")

@router.post("/", response_model=APIResponse)
async def create_template(template: TemplateCreate):
    """Create new template"""
    try:
        template_dict = template.dict()
        template_dict["sales"] = 0
        template_dict["rating"] = 4.9
        template_dict["created_at"] = datetime.utcnow()
        template_dict["updated_at"] = datetime.utcnow()
        
        template_id = await templates_repo.create(template_dict)
        
        return APIResponse(
            success=True,
            message="Template created successfully",
            data={"id": template_id}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating template: {str(e)}")

@router.put("/{template_id}", response_model=APIResponse)
async def update_template(template_id: str, template_update: TemplateUpdate):
    """Update existing template"""
    try:
        # Check if template exists
        existing_template = await templates_repo.get_by_id(template_id)
        if not existing_template:
            raise HTTPException(status_code=404, detail="Template not found")
        
        # Prepare update data
        update_dict = {k: v for k, v in template_update.dict().items() if v is not None}
        if update_dict:
            update_dict["updated_at"] = datetime.utcnow()
            
            success = await templates_repo.update(template_id, update_dict)
            if success:
                return APIResponse(
                    success=True,
                    message="Template updated successfully"
                )
            else:
                raise HTTPException(status_code=500, detail="Failed to update template")
        
        return APIResponse(
            success=True,
            message="No changes to update"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating template: {str(e)}")

@router.delete("/{template_id}", response_model=APIResponse)
async def delete_template(template_id: str):
    """Delete template"""
    try:
        # Check if template exists
        existing_template = await templates_repo.get_by_id(template_id)
        if not existing_template:
            raise HTTPException(status_code=404, detail="Template not found")
        
        success = await templates_repo.delete(template_id)
        if success:
            return APIResponse(
                success=True,
                message="Template deleted successfully"
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to delete template")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting template: {str(e)}")

@router.get("/categories/list")
async def get_template_categories():
    """Get list of all template categories with counts"""
    try:
        # Get distinct categories
        pipeline = [
            {"$match": {"active": True}},
            {"$group": {"_id": "$category", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        
        categories = []
        async for doc in templates_repo.collection.aggregate(pipeline):
            categories.append({
                "id": doc["_id"],
                "name": doc["_id"].title(),
                "count": doc["count"]
            })
        
        # Add "all" category
        total_count = await templates_repo.count({"active": True})
        all_category = {
            "id": "all",
            "name": "Todos",
            "count": total_count
        }
        
        return [all_category] + categories
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching categories: {str(e)}")

@router.post("/{template_id}/increment-sales", response_model=APIResponse)
async def increment_sales(template_id: str):
    """Increment sales count for template"""
    try:
        # Check if template exists
        existing_template = await templates_repo.get_by_id(template_id)
        if not existing_template:
            raise HTTPException(status_code=404, detail="Template not found")
        
        current_sales = existing_template.get("sales", 0)
        success = await templates_repo.update(template_id, {
            "sales": current_sales + 1,
            "updated_at": datetime.utcnow()
        })
        
        if success:
            return APIResponse(
                success=True,
                message="Sales count updated successfully"
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to update sales count")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating sales: {str(e)}")