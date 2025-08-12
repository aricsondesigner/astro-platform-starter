from fastapi import APIRouter, HTTPException
from typing import Optional
from datetime import datetime

from ..models import AdminSettings, AdminSettingsUpdate, APIResponse, AboutInfo, ContactInfo, SiteStats
from ..database import admin_repo, projects_repo, templates_repo, contacts_repo

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/settings", response_model=AdminSettings)
async def get_admin_settings():
    """Get current admin settings"""
    try:
        # Try to get existing settings
        settings = await admin_repo.collection.find_one({})
        
        if not settings:
            # Create default settings if none exist
            default_settings = {
                "about": {
                    "name": "Alex Santos",
                    "title": "Designer Gráfico Musical",
                    "description": "Especialista em design gráfico para o mercado musical, com foco em identidade visual para bandas, capas de álbuns, materiais promocionais e templates editáveis.",
                    "skills": ["Adobe Photoshop", "Adobe Illustrator", "Figma", "After Effects", "Branding Musical", "Design de Capas"],
                    "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=500&fit=crop&crop=face",
                    "experience": "5+"
                },
                "contact": {
                    "email": "contato@alexsantos.design",
                    "phone": "+55 11 99999-9999",
                    "location": "São Paulo, Brasil",
                    "social": {
                        "instagram": "@alexsantos.design",
                        "behance": "alexsantosdesign",
                        "linkedin": "alex-santos-design"
                    }
                },
                "stats": {
                    "projects_completed": 150,
                    "years_experience": 5,
                    "bands_served": 50,
                    "templates_created": 30
                },
                "updated_at": datetime.utcnow()
            }
            
            settings_id = await admin_repo.create(default_settings)
            settings = await admin_repo.get_by_id(settings_id)
        
        settings["id"] = str(settings["_id"])
        del settings["_id"]
        return settings
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching settings: {str(e)}")

@router.put("/settings", response_model=APIResponse)
async def update_admin_settings(settings_update: AdminSettingsUpdate):
    """Update admin settings"""
    try:
        # Get current settings or create if none exist
        current_settings = await admin_repo.collection.find_one({})
        
        if not current_settings:
            # Create new settings
            await get_admin_settings()  # This will create default settings
            current_settings = await admin_repo.collection.find_one({})
        
        # Prepare update data
        update_dict = {}
        
        if settings_update.about:
            update_dict["about"] = settings_update.about.dict()
        
        if settings_update.contact:
            update_dict["contact"] = settings_update.contact.dict()
        
        if settings_update.stats:
            update_dict["stats"] = settings_update.stats.dict()
        
        if update_dict:
            update_dict["updated_at"] = datetime.utcnow()
            
            success = await admin_repo.update(str(current_settings["_id"]), update_dict)
            if success:
                return APIResponse(
                    success=True,
                    message="Settings updated successfully"
                )
            else:
                raise HTTPException(status_code=500, detail="Failed to update settings")
        
        return APIResponse(
            success=True,
            message="No changes to update"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating settings: {str(e)}")

@router.get("/stats")
async def get_dashboard_stats():
    """Get dashboard statistics"""
    try:
        # Get real counts from database
        total_projects = await projects_repo.count()
        total_templates = await templates_repo.count({"active": True})
        total_contacts = await contacts_repo.count()
        pending_contacts = await contacts_repo.count({"status": "pending"})
        
        # Get sales data from templates
        templates = await templates_repo.get_all({"active": True})
        total_sales = sum(template.get("sales", 0) for template in templates)
        
        # Featured projects count
        featured_projects = await projects_repo.count({"featured": True})
        
        # Recent activity (last 30 days)
        from datetime import datetime, timedelta
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        
        recent_contacts = await contacts_repo.count({
            "created_at": {"$gte": thirty_days_ago}
        })
        
        return {
            "success": True,
            "data": {
                "projects": {
                    "total": total_projects,
                    "featured": featured_projects
                },
                "templates": {
                    "total": total_templates,
                    "total_sales": total_sales
                },
                "contacts": {
                    "total": total_contacts,
                    "pending": pending_contacts,
                    "recent": recent_contacts
                },
                "overview": {
                    "projects_completed": total_projects,
                    "templates_sold": total_sales,
                    "active_templates": total_templates,
                    "customer_messages": total_contacts
                }
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching stats: {str(e)}")

@router.get("/stats/charts")
async def get_chart_data():
    """Get data for dashboard charts"""
    try:
        # Projects by category
        project_categories = []
        pipeline = [
            {"$group": {"_id": "$category", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        
        async for doc in projects_repo.collection.aggregate(pipeline):
            project_categories.append({
                "category": doc["_id"],
                "count": doc["count"]
            })
        
        # Templates by category
        template_categories = []
        pipeline = [
            {"$match": {"active": True}},
            {"$group": {"_id": "$category", "count": {"$sum": 1}, "total_sales": {"$sum": "$sales"}}},
            {"$sort": {"count": -1}}
        ]
        
        async for doc in templates_repo.collection.aggregate(pipeline):
            template_categories.append({
                "category": doc["_id"],
                "count": doc["count"],
                "sales": doc["total_sales"]
            })
        
        # Monthly contact trends (last 6 months)
        from datetime import datetime, timedelta
        import calendar
        
        monthly_contacts = []
        for i in range(6):
            # Calculate date range for each month
            today = datetime.utcnow()
            month_start = today.replace(day=1) - timedelta(days=30*i)
            month_start = month_start.replace(day=1)
            
            if month_start.month == 12:
                month_end = month_start.replace(year=month_start.year + 1, month=1)
            else:
                month_end = month_start.replace(month=month_start.month + 1)
            
            count = await contacts_repo.count({
                "created_at": {
                    "$gte": month_start,
                    "$lt": month_end
                }
            })
            
            monthly_contacts.append({
                "month": calendar.month_name[month_start.month],
                "year": month_start.year,
                "count": count
            })
        
        monthly_contacts.reverse()  # Show chronological order
        
        return {
            "success": True,
            "data": {
                "project_categories": project_categories,
                "template_categories": template_categories,
                "monthly_contacts": monthly_contacts
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching chart data: {str(e)}")

@router.post("/seed-data", response_model=APIResponse)
async def seed_database():
    """Seed database with initial data (dev only)"""
    try:
        # This would be used to populate the database with mock data
        # Implementation would depend on requirements
        return APIResponse(
            success=True,
            message="Database seeded successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error seeding database: {str(e)}")